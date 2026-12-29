#!/usr/bin/env python3
"""
Stages Front Matter AST + Manifest TOC bundle and generates purely mathematical/geometric
(non-art) technical diagrams and rasterized mechanical SVG icons to the Affinity Desktop sandbox.
"""

import json
import math
import os
import re
import shutil
from pathlib import Path
from PIL import Image, ImageDraw

REPO_ROOT = Path(__file__).resolve().parents[2]
DESKTOP_ASSETS = Path(os.environ["USERPROFILE"]) / "Desktop" / "corsair_generated_assets"
LOCAL_DIAG_DIR = REPO_ROOT / "affinity" / "designs" / "geometric_assets"


def draw_aa_circle(draw: ImageDraw.ImageDraw, cx: float, cy: float, r: float, outline, width: int = 2, fill=None):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=outline, width=width, fill=fill)


def draw_dashed_circle(draw: ImageDraw.ImageDraw, cx: float, cy: float, r: float, color, width: int = 2, dashes: int = 72):
    for i in range(dashes):
        if i % 2 == 0:
            a0 = (360.0 / dashes) * i
            a1 = (360.0 / dashes) * (i + 0.55)
            draw.arc([cx - r, cy - r, cx + r, cy + r], start=a0, end=a1, fill=color, width=width)


def make_orbital_diagram(out_path: Path, primary_col, accent_col, secondary_col, node_bg):
    """Purely mathematical co-orbital binary-moon geometry of the Sphere (2x supersampled)."""
    S = 2400
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, cy = S / 2, S / 2

    # Subtle cardinal & diagonal axes
    for deg in [0, 45, 90, 135]:
        rad = math.radians(deg)
        dx, dy = math.cos(rad) * (S * 0.47), math.sin(rad) * (S * 0.47)
        d.line([cx - dx, cy - dy, cx + dx, cy + dy], fill=(*primary_col[:3], 55), width=2)

    # Outer degree ring with fine mathematical ticks
    r_outer = S * 0.45
    draw_aa_circle(d, cx, cy, r_outer, (*primary_col[:3], 180), width=4)
    draw_aa_circle(d, cx, cy, r_outer - 28, (*primary_col[:3], 90), width=2)
    for deg in range(0, 360, 3):
        rad = math.radians(deg)
        tick_len = 26 if deg % 30 == 0 else (16 if deg % 10 == 0 else 8)
        w = 4 if deg % 30 == 0 else 2
        x0 = cx + math.cos(rad) * (r_outer - tick_len)
        y0 = cy + math.sin(rad) * (r_outer - tick_len)
        x1 = cx + math.cos(rad) * r_outer
        y1 = cy + math.sin(rad) * r_outer
        d.line([x0, y0, x1, y1], fill=(*primary_col[:3], 190 if deg % 30 == 0 else 110), width=w)

    # Concentric shared orbits & Trojan L4/L5 arcs
    orbits = [S * 0.17, S * 0.28, S * 0.38]
    for idx, ro in enumerate(orbits):
        if idx == 1:
            draw_aa_circle(d, cx, cy, ro, (*secondary_col[:3], 210), width=5)
            draw_dashed_circle(d, cx, cy, ro + 22, (*accent_col[:3], 140), width=3, dashes=90)
        else:
            draw_dashed_circle(d, cx, cy, ro, (*primary_col[:3], 120), width=3, dashes=72)

    # Central Orange Dwarf star geometric core
    draw_aa_circle(d, cx, cy, 86, (*accent_col[:3], 60), width=2, fill=(*accent_col[:3], 35))
    draw_aa_circle(d, cx, cy, 52, (*accent_col[:3], 240), width=5, fill=node_bg)
    draw_aa_circle(d, cx, cy, 22, (*accent_col[:3], 255), width=0, fill=(*accent_col[:3], 255))

    # Gas Giants on shared middle ring (60-degree Trojan spacing) with binary moon pairs!
    r_main = orbits[1]
    for deg in [25, 145, 265]:
        rad = math.radians(deg)
        gx = cx + math.cos(rad) * r_main
        gy = cy + math.sin(rad) * r_main
        # Hill sphere & binary moon orbit
        draw_aa_circle(d, gx, gy, 118, (*secondary_col[:3], 130), width=3, fill=node_bg)
        draw_dashed_circle(d, gx, gy, 84, (*accent_col[:3], 190), width=3, dashes=28)
        # Gas giant body
        draw_aa_circle(d, gx, gy, 34, (*primary_col[:3], 255), width=5, fill=(*secondary_col[:3], 230))
        # Binary terrestrial moons
        for m_off in [40, 220]:
            mr = math.radians(deg + m_off)
            mx = gx + math.cos(mr) * 84
            my = gy + math.sin(mr) * 84
            draw_aa_circle(d, mx, my, 13, (*accent_col[:3], 255), width=3, fill=(*accent_col[:3], 255))

    # Brachistochrone transfer curve between two gas giants
    p0 = (cx + math.cos(math.radians(25)) * r_main, cy + math.sin(math.radians(25)) * r_main)
    p2 = (cx + math.cos(math.radians(145)) * r_main, cy + math.sin(math.radians(145)) * r_main)
    p1 = (cx + math.cos(math.radians(85)) * (S * 0.14), cy + math.sin(math.radians(85)) * (S * 0.14))
    pts = []
    for step in range(61):
        t = step / 60.0
        bx = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0]
        by = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]
        pts.append((bx, by))
    d.line(pts, fill=(*accent_col[:3], 235), width=6)

    out = img.resize((1200, 1200), Image.Resampling.LANCZOS)
    out.save(out_path, "PNG")


def make_polyhedral_strip(out_path: Path, stroke_col, accent_col, fill_tint):
    """Clean geometric wireframe silhouettes of d8, d10, and d12 polyhedra."""
    W, H = 1800, 480
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # 1. d8 Octahedron at x=300
    cx, cy, r = 300, 240, 165
    top, bot, left, right = (cx, cy - r), (cx, cy + r), (cx - r * 0.82, cy), (cx + r * 0.82, cy)
    mid_u, mid_d = (cx, cy - r * 0.22), (cx, cy + r * 0.28)
    d.polygon([top, right, bot, left], fill=fill_tint, outline=stroke_col, width=6)
    d.line([left, mid_d, right], fill=stroke_col, width=5)
    d.line([top, mid_d, bot], fill=accent_col, width=5)
    d.line([left, mid_u, right], fill=(*stroke_col[:3], 110), width=3)

    # 2. d10 Pentagonal Trapezohedron (Primary Resolution Die) at x=900
    cx, cy, r = 900, 240, 185
    top, bot = (cx, cy - r), (cx, cy + r)
    l_out, r_out = (cx - r * 0.86, cy - 10), (cx + r * 0.86, cy - 10)
    l_in, r_in, c_mid = (cx - r * 0.42, cy - 24), (cx + r * 0.42, cy - 24), (cx, cy + 28)
    d.polygon([top, r_out, bot, l_out], fill=(*accent_col[:3], 48), outline=accent_col, width=8)
    d.polygon([top, r_in, c_mid, l_in], fill=(*accent_col[:3], 70), outline=accent_col, width=5)
    d.line([c_mid, bot], fill=accent_col, width=6)
    d.line([l_in, l_out], fill=accent_col, width=5)
    d.line([r_in, r_out], fill=accent_col, width=5)

    # 3. d12 Dodecahedron at x=1500
    cx, cy, r = 1500, 240, 165
    outer = [(cx + math.cos(math.radians(a)) * r, cy + math.sin(math.radians(a)) * r) for a in range(-90, 270, 36)]
    inner = [(cx + math.cos(math.radians(a)) * (r * 0.52), cy + math.sin(math.radians(a)) * (r * 0.52)) for a in range(-90, 270, 72)]
    d.polygon(outer, fill=fill_tint, outline=stroke_col, width=6)
    d.polygon(inner, outline=accent_col, width=5)
    for idx, ip in enumerate(inner):
        op = outer[idx * 2]
        d.line([ip, op], fill=stroke_col, width=5)

    out = img.resize((900, 240), Image.Resampling.LANCZOS)
    out.save(out_path, "PNG")


def build_manifest_toc() -> list:
    """Extracts the exact Parts, Chapters, and Interludes from rulebook/book_manifest.yaml."""
    manifest_text = (REPO_ROOT / "rulebook" / "book_manifest.yaml").read_text(encoding="utf-8")
    # Parse entries cleanly using md_to_ast.parse_manifest
    import sys
    sys.path.insert(0, str(REPO_ROOT / "affinity" / "pipeline"))
    from md_to_ast import parse_manifest

    entries = parse_manifest(REPO_ROOT / "rulebook" / "book_manifest.yaml")
    groups = []
    # Group by part (with Front Matter first, and Interludes attached to preceding Part)
    current_group = None
    # Map manifest entry IDs to their built Affinity Specimen L JS scripts to harvest exact START_FOLIOs!
    scripts_dir = REPO_ROOT / "affinity" / "designs" / "scripts"
    id_to_script = {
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
    }

    def get_exact_folio(entry_id: str, fallback: int) -> int:
        sname = id_to_script.get(entry_id)
        if sname:
            sp = scripts_dir / sname
            if sp.exists():
                m = re.search(r"START_FOLIO\s*=\s*(\d+)", sp.read_text(encoding="utf-8"))
                if m:
                    return int(m.group(1))
        return fallback

    page_cursor = 9  # Pages 1-8 are Front Matter (Chapter 1 opens on Page 9 Recto)
    for e in entries:
        etype = e.get("type", "chapter")
        if etype == "front_matter":
            groups.append({
                "part_title": "Front Matter & Setting Primer",
                "items": [
                    {"label": "Preamble: A Note From the Author", "page": "2"},
                    {"label": "Welcome to Corsair & Reader's Guide", "page": "4"},
                    {"label": "Welcome to the Sphere", "page": "6"},
                    {"label": "The Corsairs of the Sphere", "page": "7"},
                ],
            })
            continue

        actual_folio = get_exact_folio(e["id"], page_cursor)
        words = 0
        for rf in e.get("files", []):
            txt = (REPO_ROOT / "rulebook" / rf).read_text(encoding="utf-8")
            words += len(re.findall(r"\b\w+\b", txt))
        pages = max(2, int(math.ceil(words / 520.0 / 2.0) * 2))

        if etype == "chapter":
            part_name = e.get("part", "Core Rulebook")
            if current_group is None or current_group["part_title"] != part_name:
                current_group = {"part_title": part_name, "items": []}
                groups.append(current_group)
            ch_num = e.get("chapter_number", "")
            current_group["items"].append({
                "label": f"Chapter {ch_num}: {e['title']}",
                "page": str(actual_folio),
            })
        elif etype == "interlude":
            if current_group is not None:
                current_group["items"].append({
                    "label": f"Interlude — {e['title']}",
                    "page": str(actual_folio),
                })
        elif etype == "appendix":
            part_name = e.get("part", "Back Matter")
            if current_group is None or current_group["part_title"] != part_name:
                current_group = {"part_title": part_name, "items": []}
                groups.append(current_group)
            current_group["items"].append({
                "label": f"Appendix: {e['title']}",
                "page": str(actual_folio),
            })
        page_cursor = actual_folio + pages

    return groups


def main():
    LOCAL_DIAG_DIR.mkdir(parents=True, exist_ok=True)
    DESKTOP_ASSETS.mkdir(parents=True, exist_ok=True)

    # 1. Generate geometric orbital & polyhedral diagrams (light, dark, copper)
    diagrams = [
        ("diag_orbits_atlas.png", lambda p: make_orbital_diagram(p, (15, 23, 42, 255), (217, 119, 6, 255), (2, 132, 199, 255), (251, 248, 241, 235))),
        ("diag_orbits_blueprint.png", lambda p: make_orbital_diagram(p, (56, 189, 248, 255), (251, 191, 36, 255), (14, 165, 233, 255), (10, 18, 34, 235))),
        ("diag_orbits_copper.png", lambda p: make_orbital_diagram(p, (69, 26, 3, 255), (180, 83, 9, 255), (15, 118, 110, 255), (252, 249, 242, 240))),
        ("diag_dice_light.png", lambda p: make_polyhedral_strip(p, (15, 23, 42, 230), (217, 119, 6, 255), (2, 132, 199, 28))),
        ("diag_dice_dark.png", lambda p: make_polyhedral_strip(p, (125, 211, 252, 235), (251, 191, 36, 255), (56, 189, 248, 35))),
    ]
    for fname, fn in diagrams:
        local_p = LOCAL_DIAG_DIR / fname
        fn(local_p)
        shutil.copy2(local_p, DESKTOP_ASSETS / fname)
        print(f"[OK] Generated geometric diagram: {fname}")

    # 2. Bundle AST + Manifest TOC
    ast_path = DESKTOP_ASSETS / "ast" / "00_front_matter.json"
    ast_data = json.loads(ast_path.read_text(encoding="utf-8"))
    toc_groups = build_manifest_toc()

    bundle = {
        "book_title": "Corsair Roleplaying Game",
        "version": "0.0.1",
        "toc_groups": toc_groups,
        "sections": ast_data["sections"],
    }
    bundle_path = DESKTOP_ASSETS / "ast" / "front_matter_bundle.json"
    bundle_path.write_text(json.dumps(bundle, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[OK] Wrote Front Matter bundle ({len(bundle['sections'])} sections, {len(toc_groups)} TOC parts) to {bundle_path}")


if __name__ == "__main__":
    main()
