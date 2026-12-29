#!/usr/bin/env python3
"""
Exports all modular `.afpub` chapters in `rulebook/book_manifest.yaml` order via
Affinity Publisher MCP and merges them into a single bookmarked PDF:
    `affinity/Corsair_Core_Rulebook.pdf`

Features:
- Uses Affinity Publisher's native PDF export engine (`PDF (digital - high quality)` by default,
  or `--preset "PDF (for print)"` / `"PDF (digital - small size)"` / `"PDF/X-4"`).
- Caches per-chapter PDFs in `affinity/pdfs/chapters/` and only re-exports chapters whose
  `.afpub` is newer than the cached PDF (pass `--force` to re-export everything).
- Inserts clean blank verso spacer pages between odd-ending chapters so printed folios
  (1..258) match PDF page indices 1:1 and two-page spread view aligns verso/recto perfectly
  (disable with `--no-blank-versos`).
- Generates a hierarchical PDF outline (bookmarks) grouped by Part and Chapter/Interlude.
"""

import argparse
import json
import os
import queue
import re
import shutil
import sys
import threading
import urllib.request
from pathlib import Path

from pypdf import PdfReader, PdfWriter

REPO_ROOT = Path(__file__).resolve().parents[1]
DESKTOP = Path(os.environ["USERPROFILE"]) / "Desktop"
DESKTOP_STAGING = DESKTOP / "corsair_pdf_staging"
DESKTOP_PDFS = DESKTOP_STAGING / "pdfs"
CHAPTERS_PDF_DIR = REPO_ROOT / "affinity" / "pdfs" / "chapters"
DEFAULT_OUT_PDF = REPO_ROOT / "affinity" / "Corsair_Core_Rulebook.pdf"
SCRIPTS_DIR = REPO_ROOT / "affinity" / "designs" / "scripts"

sys.path.insert(0, str(REPO_ROOT / "affinity" / "pipeline"))
from md_to_ast import parse_manifest  # noqa: E402


ID_TO_SCRIPT = {
    "00_front_matter": "build_front_matter_specimen_l.js",
    "01_core_mechanics": "build_chapter_01_specimen_l.js",
    "interlude_01_municipal_roadblock": "build_interlude_01_specimen_l.js",
    "02_characters": "build_chapter_02_specimen_l.js",
    "03_classes": "build_chapter_03_specimen_l.js",
    "interlude_02_post_war": "build_interlude_02_specimen_l.js",
    "04_combat": "build_chapter_04_specimen_l.js",
    "05_armory": "build_chapter_05_specimen_l.js",
    "06_starships": "build_chapter_06_specimen_l.js",
    "07_downtime": "build_chapter_07_specimen_l.js",
    "interlude_03_great_tithe": "build_interlude_03_specimen_l.js",
    "08_gazetteer": "build_chapter_08_specimen_l.js",
    "09_factions_and_history": "build_chapter_09_specimen_l.js",
    "interlude_04_space_tourism": "build_interlude_04_specimen_l.js",
    "10_gm_operations": "build_chapter_10_specimen_l.js",
    "11_gm_threats_and_rewards": "build_chapter_11_specimen_l.js",
    "12_forbidden_archives": "build_chapter_12_specimen_l.js",
    "13_appendix": "build_chapter_13_specimen_l.js",
    "99_back_cover": "build_back_cover_specimen_l.js",
}


def get_expected_folio_and_pages(entry_id: str) -> tuple[int | None, int | None]:
    sname = ID_TO_SCRIPT.get(entry_id)
    if not sname:
        return None, None
    sp = SCRIPTS_DIR / sname
    if not sp.exists():
        return None, None
    txt = sp.read_text(encoding="utf-8")
    m_sf = re.search(r"START_FOLIO\s*=\s*(\d+)", txt)
    m_pc = re.search(r"PAGE_COUNT\s*=\s*(\d+)", txt)
    return (int(m_sf.group(1)) if m_sf else None), (int(m_pc.group(1)) if m_pc else None)


class AffinityMCPClient:
    def __init__(self, endpoint_host: str = "http://[::1]:6767"):
        self.host = endpoint_host
        self.q: queue.Queue = queue.Queue()
        self.req_id = 0
        self.post_url = ""

    def connect(self):
        req = urllib.request.Request(f"{self.host}/sse", headers={"Accept": "text/event-stream"})

        def read_sse():
            with urllib.request.urlopen(req) as resp:
                while True:
                    raw = resp.readline()
                    if not raw:
                        break
                    s = raw.decode("utf-8").strip()
                    if s.startswith("data:"):
                        payload = s[5:].strip()
                        try:
                            self.q.put(json.loads(payload))
                        except Exception:
                            self.q.put(payload)

        threading.Thread(target=read_sse, daemon=True).start()
        ep = self.q.get(timeout=10)
        while not isinstance(ep, str) or not ep.startswith("/"):
            ep = self.q.get(timeout=10)
        self.post_url = self.host + ep

        self._call("initialize", {
            "protocolVersion": "2025-11-25",
            "capabilities": {},
            "clientInfo": {"name": "Antigravity-PDF-Exporter", "version": "1.0.0"},
        })
        self._notify("notifications/initialized")
        self._call("tools/call", {
            "name": "read_sdk_documentation_topic",
            "arguments": {"filename": "preamble"},
        })

    def _send(self, msg: dict):
        data = json.dumps(msg).encode("utf-8")
        r = urllib.request.Request(self.post_url, data=data, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(r, timeout=30):
            pass

    def _notify(self, method: str, params: dict | None = None):
        msg = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            msg["params"] = params
        self._send(msg)

    def _call(self, method: str, params: dict, timeout: int = 300) -> dict:
        self.req_id += 1
        rid = self.req_id
        self._send({"jsonrpc": "2.0", "id": rid, "method": method, "params": params})
        while True:
            item = self.q.get(timeout=timeout)
            if isinstance(item, dict) and item.get("id") == rid:
                if "error" in item:
                    raise RuntimeError(f"JSON-RPC Error (id={rid}): {item['error']}")
                return item

    def execute_script(self, script: str, timeout: int = 300) -> str:
        res = self._call("tools/call", {"name": "execute_script", "arguments": {"script": script}}, timeout=timeout)
        content = res.get("result", {}).get("content", [])
        out = "\n".join(c.get("text", "") for c in content if isinstance(c, dict))
        if res.get("result", {}).get("isError"):
            raise RuntimeError(f"Affinity script error:\n{out}")
        return out


def export_chapter_pdf(
    client: AffinityMCPClient,
    afpub_path: Path,
    dest_pdf: Path,
    preset: str,
    page_count_hint: int | None,
    spreads_mode: bool = False,
) -> Path:
    DESKTOP_STAGING.mkdir(parents=True, exist_ok=True)
    DESKTOP_PDFS.mkdir(parents=True, exist_ok=True)

    staged_afpub = DESKTOP_STAGING / afpub_path.name
    shutil.copy2(afpub_path, staged_afpub)

    staged_pdf = DESKTOP_PDFS / f"{afpub_path.stem}.pdf"
    if staged_pdf.exists():
        staged_pdf.unlink()

    page_range = f"1-{page_count_hint}" if page_count_hint else "1-999"
    area_expr = (
        "FileExportArea.createForWholeDocument()"
        if spreads_mode
        else f"FileExportArea.createForPages({json.dumps(page_range)})"
    )

    js = f"""
const {{ Application }} = require('/application.js');
const {{ Document, FileExportOptions, FileExportArea }} = require('/document.js');

const inPath  = Application.userDesktopPath + '/corsair_pdf_staging/' + {json.dumps(afpub_path.name)};
const outPath = Application.userDesktopPath + '/corsair_pdf_staging/pdfs/' + {json.dumps(afpub_path.stem + '.pdf')};

const doc = Document.load(inPath);
if (!doc) {{
    throw new Error('Failed to load document: ' + inPath);
}}
const opts = FileExportOptions.createWithPresetName({json.dumps(preset)});
const area = {area_expr};
doc.export(outPath, opts, area);
try {{ doc.close(); }} catch (e) {{ console.log('CLOSE_WARN=' + e); }}
console.log('EXPORTED=' + outPath);
"""
    out = client.execute_script(js, timeout=300)
    if not staged_pdf.exists():
        raise RuntimeError(f"Expected exported PDF not found at {staged_pdf}\nScript output:\n{out}")

    dest_pdf.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(staged_pdf, dest_pdf)
    return dest_pdf


def merge_rulebook_pdfs(
    entries: list[dict],
    chapter_pdfs: dict[str, Path],
    out_pdf: Path,
    add_blank_versos: bool = True,
) -> dict:
    writer = PdfWriter()
    part_bookmarks: dict[str, object] = {}
    current_part_key = "Front Matter & Setting Primer"

    total_pages = 0
    blank_pages_added = 0
    report = []

    for e in entries:
        eid = e["id"]
        etype = e.get("type", "chapter")
        pdf_path = chapter_pdfs[eid]
        reader = PdfReader(str(pdf_path))
        num_pages = len(reader.pages)
        start_folio, _ = get_expected_folio_and_pages(eid)

        # Insert blank verso spacer if this chapter begins on an odd Recto folio
        # and the merged PDF currently has an odd number of pages (i.e. next page would be even/verso).
        if add_blank_versos and etype == "back_cover":
            # Back Cover must land on an even (verso) final page
            if len(writer.pages) % 2 == 0:
                mb = reader.pages[0].mediabox
                writer.add_blank_page(width=float(mb.width), height=float(mb.height))
                blank_pages_added += 1
        elif add_blank_versos and etype != "front_matter" and start_folio is not None:
            while (len(writer.pages) + 1) < start_folio:
                # Match A4 dimensions from first page of this chapter
                mb = reader.pages[0].mediabox
                writer.add_blank_page(width=float(mb.width), height=float(mb.height))
                blank_pages_added += 1

        start_page_idx = len(writer.pages)  # 0-based
        for page in reader.pages:
            writer.add_page(page)

        # Build hierarchical PDF outline (Part -> Chapter/Interlude)
        if etype == "front_matter":
            part_title = "Front Matter & Setting Primer"
            current_part_key = part_title
            label = "Front Matter & Table of Contents"
        elif etype == "chapter":
            part_title = e.get("part", "Core Rulebook")
            current_part_key = part_title
            label = f"Chapter {e.get('chapter_number', '')}: {e['title']}"
        elif etype == "interlude":
            part_title = current_part_key
            label = f"Interlude — {e['title']}"
        elif etype == "appendix":
            part_title = e.get("part", "Back Matter")
            current_part_key = part_title
            label = f"Appendix: {e['title']}"
        elif etype == "back_cover":
            part_title = "Back Matter"
            current_part_key = part_title
            label = "Back Cover"
        else:
            part_title = current_part_key
            label = e["title"]

        if part_title not in part_bookmarks:
            part_bookmarks[part_title] = writer.add_outline_item(part_title, start_page_idx)
        writer.add_outline_item(label, start_page_idx, parent=part_bookmarks[part_title])

        report.append({
            "id": eid,
            "label": label,
            "pdf_start_page": start_page_idx + 1,
            "pdf_end_page": start_page_idx + num_pages,
            "pages": num_pages,
            "expected_folio": start_folio,
        })
        total_pages = len(writer.pages)

    writer.add_metadata({
        "/Title": "Corsair Roleplaying Game — Core Rulebook",
        "/Author": "Péter Csiszár",
        "/Subject": "Corsair Core Rulebook v0.0.1",
        "/Creator": "Affinity Publisher + Corsair Automated Publishing Pipeline",
    })
    writer.page_layout = "/TwoPageRight"

    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    with open(out_pdf, "wb") as f:
        writer.write(f)

    return {
        "out_pdf": out_pdf,
        "total_pages": total_pages,
        "blank_pages_added": blank_pages_added,
        "chapters": report,
    }


def main():
    ap = argparse.ArgumentParser(description="Export all Affinity chapters to PDF and merge into a single bookmarked rulebook PDF.")
    ap.add_argument("--preset", default="PDF (digital - high quality)", help='Affinity PDF export preset (default: "PDF (digital - high quality)").')
    ap.add_argument("--output", default=str(DEFAULT_OUT_PDF), help="Destination path for merged PDF.")
    ap.add_argument("--force", action="store_true", help="Re-export all chapters even if cached chapter PDFs are newer than .afpub.")
    ap.add_argument("--merge-only", action="store_true", help="Skip Affinity export and merge existing cached chapter PDFs.")
    ap.add_argument("--spreads", action="store_true", help="Export facing spreads instead of individual single A4 pages.")
    ap.add_argument("--no-blank-versos", action="store_true", help="Do not insert blank verso pages between odd-ending chapters.")
    args = ap.parse_args()

    entries = parse_manifest(REPO_ROOT / "rulebook" / "book_manifest.yaml")
    back_cover_afpub = REPO_ROOT / "affinity" / "chapters" / "99_Back_Cover.afpub"
    if back_cover_afpub.exists():
        entries.append({
            "id": "99_back_cover",
            "type": "back_cover",
            "title": "Back Cover",
            "part": "Back Matter",
            "afpub": "affinity/chapters/99_Back_Cover.afpub",
        })
    chapter_pdfs: dict[str, Path] = {}
    to_export: list[tuple[dict, Path, Path, int | None]] = []

    for e in entries:
        afpub_rel = e.get("afpub")
        if not afpub_rel:
            continue
        afpub_path = REPO_ROOT / afpub_rel
        if not afpub_path.exists():
            raise FileNotFoundError(f"Missing chapter .afpub: {afpub_path}")
        dest_pdf = CHAPTERS_PDF_DIR / f"{afpub_path.stem}.pdf"
        chapter_pdfs[e["id"]] = dest_pdf
        _, page_hint = get_expected_folio_and_pages(e["id"])

        needs_export = args.force or (not dest_pdf.exists()) or (afpub_path.stat().st_mtime > dest_pdf.stat().st_mtime)
        if needs_export and not args.merge_only:
            to_export.append((e, afpub_path, dest_pdf, page_hint))

    if to_export:
        print(f"[INFO] Connecting to Affinity Publisher MCP to export {len(to_export)} chapter(s) using preset '{args.preset}'...")
        client = AffinityMCPClient()
        client.connect()
        for idx, (e, afpub_path, dest_pdf, page_hint) in enumerate(to_export, 1):
            print(f"  [{idx:02d}/{len(to_export):02d}] Exporting {afpub_path.name} -> {dest_pdf.name} ...", flush=True)
            export_chapter_pdf(client, afpub_path, dest_pdf, args.preset, page_hint, spreads_mode=args.spreads)
            size_mb = dest_pdf.stat().st_size / (1024 * 1024)
            print(f"           OK ({size_mb:.2f} MB)", flush=True)
    else:
        print("[INFO] All chapter PDFs are up to date; proceeding directly to merge.")

    out_pdf = Path(args.output)
    res = merge_rulebook_pdfs(entries, chapter_pdfs, out_pdf, add_blank_versos=(not args.no_blank_versos))
    size_mb = out_pdf.stat().st_size / (1024 * 1024)

    print("\n================ MERGED RULEBOOK PDF SUMMARY ================")
    print(f"Output:      {out_pdf} ({size_mb:.2f} MB)")
    print(f"Total Pages: {res['total_pages']} (including {res['blank_pages_added']} blank verso spacer pages)")
    print("-------------------------------------------------------------")
    for ch in res["chapters"]:
        exp = f"folio {ch['expected_folio']}" if ch["expected_folio"] else "front"
        print(f"  p. {ch['pdf_start_page']:>3d}-{ch['pdf_end_page']:<3d} ({ch['pages']:>2d}pp, {exp:>9s}) | {ch['label']}")
    print("=============================================================")


if __name__ == "__main__":
    main()
