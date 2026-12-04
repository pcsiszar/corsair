#!/usr/bin/env python3
"""
Deterministic Markdown-to-AST Compiler for Corsair Affinity Publisher Automation.

Reads `rulebook/book_manifest.yaml` (without requiring external PyYAML if unavailable),
validates that every source file exists and contains zero residual hyperlinks,
normalizes heading depths across multi-file chapters, and emits structured JSON
blocks (headings, inline styled runs, lists, tables, callouts, code blocks) ready
to stage into `~/Desktop/corsair_generated_assets/ast/` for Affinity JS scripts.

Usage:
  python affinity/pipeline/md_to_ast.py --check
  python affinity/pipeline/md_to_ast.py --chapter 01_core_mechanics
  python affinity/pipeline/md_to_ast.py --all
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List


REPO_ROOT = Path(__file__).resolve().parents[2]
RULEBOOK_DIR = REPO_ROOT / "rulebook"
MANIFEST_PATH = RULEBOOK_DIR / "book_manifest.yaml"
DEFAULT_OUT_DIR = Path(os.environ.get("USERPROFILE", str(Path.home()))) / "Desktop" / "corsair_generated_assets" / "ast"


def parse_manifest(manifest_path: Path) -> List[Dict[str, Any]]:
    """Lightweight parser for book_manifest.yaml (works with zero third-party packages)."""
    entries: List[Dict[str, Any]] = []
    current: Dict[str, Any] | None = None
    in_sequence = False
    in_files = False

    for raw_line in manifest_path.read_text(encoding="utf-8").splitlines():
        line = re.sub(r"\s+#.*$", "", raw_line).rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("sequence:"):
            in_sequence = True
            continue
        if not in_sequence:
            continue

        m_item = re.match(r"^\s*-\s+id:\s*\"?([^\"]+)\"?$", line)
        if m_item:
            if current:
                entries.append(current)
            current = {"id": m_item.group(1), "files": []}
            in_files = False
            continue

        if current is None:
            continue

        if re.match(r"^\s+files:\s*$", line):
            in_files = True
            continue

        if in_files:
            m_file = re.match(r"^\s*-\s+\"?([^\"]+)\"?$", line)
            if m_file:
                current["files"].append(m_file.group(1))
                continue
            else:
                in_files = False

        m_kv = re.match(r"^\s+([a-zA-Z0-9_]+):\s*(.+)$", line)
        if m_kv:
            k, v = m_kv.group(1), m_kv.group(2).strip().strip('"')
            current[k] = int(v) if v.isdigit() else v

    if current:
        entries.append(current)
    return entries


INLINE_TOKEN_RE = re.compile(
    r"(\*\*\*[^*]+\*\*\*|\*\*[^*]+\*\*|\*[^*\n]+\*|`[^`\n]+`)"
)


def parse_inline_runs(text: str) -> List[Dict[str, str]]:
    """Split paragraph/list/cell text into styled runs for Affinity StoryBuilder."""
    runs: List[Dict[str, str]] = []
    pos = 0
    for m in INLINE_TOKEN_RE.finditer(text):
        if m.start() > pos:
            runs.append({"style": "regular", "text": text[pos:m.start()]})
        tok = m.group(0)
        if tok.startswith("***") and tok.endswith("***"):
            runs.append({"style": "bold_italic", "text": tok[3:-3]})
        elif tok.startswith("**") and tok.endswith("**"):
            runs.append({"style": "bold", "text": tok[2:-2]})
        elif tok.startswith("*") and tok.endswith("*"):
            runs.append({"style": "italic", "text": tok[1:-1]})
        elif tok.startswith("`") and tok.endswith("`"):
            runs.append({"style": "mono", "text": tok[1:-1]})
        pos = m.end()
    if pos < len(text):
        runs.append({"style": "regular", "text": text[pos:]})
    return runs


def parse_markdown_file(md_path: Path, shift_headings_by: int = 0) -> Dict[str, Any]:
    """Parse a single markdown file into clean layout blocks and verify zero hyperlinks."""
    raw = md_path.read_text(encoding="utf-8")
    lines = raw.splitlines()
    blocks: List[Dict[str, Any]] = []
    link_warnings: List[str] = []

    for idx, l in enumerate(lines, start=1):
        if re.search(r"(?<!!)\[[^\]]+\]\([^\)]+\)", l):
            link_warnings.append(f"{md_path.relative_to(RULEBOOK_DIR)}:{idx}: {l.strip()}")

    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Horizontal rule
        if re.match(r"^-{3,}\s*$", stripped):
            blocks.append({"type": " thematic_break".strip()})
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            i += 1
            code_lines = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # consume closing ```
            blocks.append({"type": "code_block", "language": lang, "text": "\n".join(code_lines)})
            continue

        # Display math block $$ ... $$
        if stripped.startswith("$$"):
            if stripped.endswith("$$") and len(stripped) > 4:
                blocks.append({"type": "formula", "text": stripped[2:-2].strip()})
                i += 1
                continue
            i += 1
            math_lines = []
            while i < n and not lines[i].strip().endswith("$$"):
                math_lines.append(lines[i])
                i += 1
            i += 1
            blocks.append({"type": "formula", "text": "\n".join(math_lines).strip()})
            continue

        # Heading
        m_head = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m_head:
            level = min(6, max(1, len(m_head.group(1)) + shift_headings_by))
            title_text = m_head.group(2).strip()
            blocks.append({
                "type": "heading",
                "level": level,
                "text": title_text,
                "runs": parse_inline_runs(title_text),
            })
            i += 1
            continue

        # Blockquote / Callout / Example
        if stripped.startswith(">"):
            q_lines = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(re.sub(r"^>\s?", "", lines[i]))
                i += 1
            alert_type = "quote"
            title = None
            if q_lines:
                m_alert = re.match(r"^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION|EXAMPLE)\]\s*(.*)$", q_lines[0].strip(), re.IGNORECASE)
                m_h = re.match(r"^#{1,4}\s+(.*)$", q_lines[0].strip())
                if m_alert:
                    alert_type = m_alert.group(1).lower()
                    title = m_alert.group(2).strip() or alert_type.capitalize()
                    q_lines = q_lines[1:]
                elif m_h:
                    alert_type = "callout"
                    title = m_h.group(1).strip()
                    q_lines = q_lines[1:]
            body_text = "\n".join(q_lines).strip()
            blocks.append({
                "type": "callout",
                "variant": alert_type,
                "title": title,
                "text": body_text,
                "paragraphs": [
                    parse_inline_runs(" ".join(p.splitlines()))
                    for p in re.split(r"\n\s*\n", body_text) if p.strip()
                ],
            })
            continue

        # Pipe Table
        if "|" in stripped and i + 1 < n and re.match(r"^\|?[\s:\-|]+\|[\s:\-|]*$", lines[i + 1].strip()):
            def split_row(r: str) -> List[str]:
                r = r.strip()
                if r.startswith("|"):
                    r = r[1:]
                if r.endswith("|"):
                    r = r[:-1]
                return [c.strip() for c in r.split("|")]

            headers = split_row(lines[i])
            i += 2  # skip header + separator
            rows = []
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append(split_row(lines[i]))
                i += 1
            blocks.append({
                "type": "table",
                "num_cols": len(headers),
                "num_rows": len(rows) + 1,
                "headers": headers,
                "rows": rows,
            })
            continue

        # Bullet or Ordered List
        m_list = re.match(r"^(\s*)([*\-]|\d+\.)\s+(.*)$", line)
        if m_list:
            ordered = m_list.group(2).endswith(".")
            items = []
            while i < n:
                ml = re.match(r"^(\s*)([*\-]|\d+\.)\s+(.*)$", lines[i])
                if ml:
                    indent = len(ml.group(1)) // 2
                    item_lines = [ml.group(3).strip()]
                    i += 1
                    while i < n and lines[i].strip() and not re.match(r"^(\s*)([*\-]|\d+\.)\s+", lines[i]) and not re.match(r"^(#{1,6}\s+|>\s*|-{3,}\s*$)", lines[i].strip()):
                        item_lines.append(lines[i].strip())
                        i += 1
                    joined = " ".join(item_lines)
                    items.append({"indent": indent, "text": joined, "runs": parse_inline_runs(joined)})
                else:
                    break
            blocks.append({"type": "list", "ordered": ordered, "items": items})
            continue

        # Standard Paragraph
        para_lines = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if not nxt or re.match(r"^(#{1,6}\s+|>\s*|```|\$\$|-{3,}\s*$|[*\-]\s+|\d+\.\s+)", nxt):
                break
            if "|" in nxt and i + 1 < n and re.match(r"^\|?[\s:\-|]+\|[\s:\-|]*$", lines[i + 1].strip()):
                break
            para_lines.append(nxt)
            i += 1
        para_text = " ".join(para_lines)
        blocks.append({
            "type": "paragraph",
            "text": para_text,
            "runs": parse_inline_runs(para_text),
        })

    word_count = len(re.findall(r"\b\w+\b", raw))
    return {
        "source_file": str(md_path.relative_to(RULEBOOK_DIR)).replace("\\", "/"),
        "word_count": word_count,
        "blocks": blocks,
        "link_warnings": link_warnings,
    }


def compile_entry(entry: Dict[str, Any], out_dir: Path | None = None) -> Dict[str, Any]:
    is_front_matter = entry.get("type") == "front_matter"
    sections = []
    total_words = 0
    all_warnings: List[str] = []

    for idx, rel_file in enumerate(entry["files"]):
        md_path = RULEBOOK_DIR / rel_file
        if not md_path.exists():
            raise FileNotFoundError(f"Missing manifest file: {md_path}")
        # In multi-file chapters, file 0 keeps # as H1 (Chapter Opener), files 1+ shift # -> H2
        shift = 0 if (idx == 0 or is_front_matter) else 1
        parsed = parse_markdown_file(md_path, shift_headings_by=shift)
        sections.append(parsed)
        total_words += parsed["word_count"]
        all_warnings.extend(parsed["link_warnings"])

    payload = {
        "id": entry["id"],
        "type": entry.get("type", "chapter"),
        "part": entry.get("part"),
        "chapter_number": entry.get("chapter_number"),
        "title": entry.get("title"),
        "afpub": entry.get("afpub"),
        "layout": entry.get("layout", "two_column"),
        "total_words": total_words,
        "estimated_2col_pages": round(total_words / 550.0, 1),
        "sections": sections,
    }

    if out_dir is not None:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / f"{entry['id']}.json"
        out_file.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")

    return {"payload": payload, "warnings": all_warnings}


def main():
    parser = argparse.ArgumentParser(description="Compile Corsair Markdown chapters to Affinity JSON AST.")
    parser.add_argument("--check", action="store_true", help="Validate manifest, file coverage, and zero residual links without writing files.")
    parser.add_argument("--chapter", type=str, help="Compile a single chapter/entry ID (e.g. 01_core_mechanics).")
    parser.add_argument("--all", action="store_true", help="Compile all manifest entries to JSON AST.")
    parser.add_argument("--out-dir", type=str, default=str(DEFAULT_OUT_DIR), help="Target directory for AST JSON files.")
    args = parser.parse_args()

    entries = parse_manifest(MANIFEST_PATH)
    out_dir = None if args.check else Path(args.out_dir)

    if args.chapter:
        entries = [e for e in entries if e["id"] == args.chapter]
        if not entries:
            print(f"Error: Chapter ID '{args.chapter}' not found in {MANIFEST_PATH}", file=sys.stderr)
            sys.exit(1)

    manifest_files = set()
    grand_words = 0
    grand_warnings: List[str] = []

    print(f"{'ID':<34} | {'Files':>5} | {'Words':>7} | {'~Pages':>6} | {'Target .afpub'}")
    print("-" * 96)
    for entry in entries:
        for f in entry["files"]:
            manifest_files.add(f)
        res = compile_entry(entry, out_dir=out_dir)
        p = res["payload"]
        grand_words += p["total_words"]
        grand_warnings.extend(res["warnings"])
        print(f"{p['id']:<34} | {len(entry['files']):>5} | {p['total_words']:>7,} | {p['estimated_2col_pages']:>6.1f} | {p['afpub']}")

    print("-" * 96)
    print(f"Total Entries: {len(entries)} | Total Words: {grand_words:,} (~{round(grand_words / 550)} 2-col pages)")

    if not args.chapter:
        disk_md = {
            str(p.relative_to(RULEBOOK_DIR)).replace("\\", "/")
            for p in RULEBOOK_DIR.rglob("*.md")
        }
        untracked = sorted(disk_md - manifest_files)
        if untracked:
            print(f"\n[ERROR] Untracked markdown files not in book_manifest.yaml: {untracked}", file=sys.stderr)
            sys.exit(1)
        else:
            print(f"[OK] 100% file coverage: All {len(disk_md)} markdown files in rulebook/ are mapped in book_manifest.yaml.")

    if grand_warnings:
        print(f"\n[WARNING] Found {len(grand_warnings)} residual markdown hyperlinks:", file=sys.stderr)
        for w in grand_warnings[:20]:
            print(f"  - {w}", file=sys.stderr)
        sys.exit(1)
    else:
        print("[OK] Zero residual markdown hyperlinks found across compiled chapters.")

    if out_dir is not None:
        print(f"[OK] Wrote JSON AST files to: {out_dir}")


if __name__ == "__main__":
    main()

