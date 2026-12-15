#!/usr/bin/env python3
"""
Rasterizes geometric mechanical SVG icons from `assets/images/icons/mechanical/*.svg`
into crisp, 8x-supersampled transparent PNGs (128x128) in:
  - `assets/images/icons/mechanical/png/<name>.png`
  - `~/Desktop/corsair_generated_assets/icons/<name>.png`

Pure Python + Pillow (zero external system binaries required).
"""

import math
import os
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image, ImageDraw

REPO_ROOT = Path(__file__).resolve().parents[2]
SVG_DIR = REPO_ROOT / "assets" / "images" / "icons" / "mechanical"
PNG_DIR = SVG_DIR / "png"
DESKTOP_ICONS = Path(os.environ["USERPROFILE"]) / "Desktop" / "corsair_generated_assets" / "icons"


def parse_color(val: str | None, opacity: float = 1.0):
    if not val or val.strip().lower() == "none":
        return None
    val = val.strip()
    if val.startswith("#"):
        h = val[1:]
        if len(h) == 3:
            r, g, b = (int(c * 2, 16) for c in h)
        elif len(h) == 6:
            r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        else:
            return None
        return (r, g, b, max(0, min(255, int(round(opacity * 255)))))
    return None


def parse_points(pts_str: str, scale: float):
    nums = [float(x) for x in re.findall(r"[-+]?\d*\.?\d+", pts_str)]
    return [(nums[i] * scale, nums[i + 1] * scale) for i in range(0, len(nums) - 1, 2)]


def draw_thick_polyline(draw: ImageDraw.ImageDraw, pts, color, width: int, closed: bool = False):
    if len(pts) < 2:
        return
    if closed:
        pts = list(pts) + [pts[0]]
    draw.line(pts, fill=color, width=width, joint="curve")
    r = width / 2.0
    for x, y in pts:
        draw.ellipse([x - r, y - r, x + r, y + r], fill=color)


def arc_to_points(x1: float, y1: float, rx: float, ry: float, phi_deg: float, fa: int, fs: int, x2: float, y2: float, steps: int = 24):
    """SVG 1.1 F.6.5 endpoint-to-center arc parameterization."""
    if (x1 == x2 and y1 == y2) or rx == 0 or ry == 0:
        return [(x2, y2)]
    rx, ry = abs(rx), abs(ry)
    phi = math.radians(phi_deg % 360.0)
    cos_p, sin_p = math.cos(phi), math.sin(phi)
    dx2, dy2 = (x1 - x2) / 2.0, (y1 - y2) / 2.0
    x1p = cos_p * dx2 + sin_p * dy2
    y1p = -sin_p * dx2 + cos_p * dy2
    lam = (x1p ** 2) / (rx ** 2) + (y1p ** 2) / (ry ** 2)
    if lam > 1.0:
        s_lam = math.sqrt(lam)
        rx *= s_lam
        ry *= s_lam
    num = max(0.0, rx ** 2 * ry ** 2 - rx ** 2 * y1p ** 2 - ry ** 2 * x1p ** 2)
    den = rx ** 2 * y1p ** 2 + ry ** 2 * x1p ** 2
    coef = math.sqrt(num / den) if den > 0 else 0.0
    if bool(fa) == bool(fs):
        coef = -coef
    cxp = coef * (rx * y1p / ry)
    cyp = coef * (-ry * x1p / rx)
    mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
    cx_c = cos_p * cxp - sin_p * cyp + mx
    cy_c = sin_p * cxp + cos_p * cyp + my

    def vec_angle(ux, uy, vx, vy):
        dot = ux * vx + uy * vy
        mag = math.hypot(ux, uy) * math.hypot(vx, vy)
        ang = math.acos(max(-1.0, min(1.0, dot / mag))) if mag > 0 else 0.0
        return -ang if (ux * vy - uy * vx) < 0 else ang

    ux, uy = (x1p - cxp) / rx, (y1p - cyp) / ry
    vx, vy = (-x1p - cxp) / rx, (-y1p - cyp) / ry
    theta1 = vec_angle(1.0, 0.0, ux, uy)
    dtheta = vec_angle(ux, uy, vx, vy)
    if not fs and dtheta > 0:
        dtheta -= 2.0 * math.pi
    elif fs and dtheta < 0:
        dtheta += 2.0 * math.pi

    pts = []
    for k in range(1, steps + 1):
        th = theta1 + dtheta * (k / steps)
        ct, st = math.cos(th), math.sin(th)
        px = cos_p * rx * ct - sin_p * ry * st + cx_c
        py = sin_p * rx * ct + cos_p * ry * st + cy_c
        pts.append((px, py))
    return pts


def parse_path_subpaths(d: str, scale: float):
    """Parse SVG path commands (M/m, L/l, H/h, V/v, Q/q, C/c, A/a, Z/z) into polylines."""
    tokens = re.findall(r"[MmLlHhVvQqCcAaZz]|[-+]?\d*\.?\d+", d)
    subpaths = []
    cur_pts = []
    cx, cy = 0.0, 0.0
    sx, sy = 0.0, 0.0
    cmd = None
    i = 0

    def next_f():
        nonlocal i
        v = float(tokens[i])
        i += 1
        return v

    while i < len(tokens):
        if re.match(r"^[A-Za-z]$", tokens[i]):
            cmd = tokens[i]
            i += 1
            if cmd in ("Z", "z"):
                if cur_pts:
                    subpaths.append((cur_pts, True))
                    cur_pts = []
                cx, cy = sx, sy
                continue
        if cmd in ("M", "m"):
            if cur_pts:
                subpaths.append((cur_pts, False))
                cur_pts = []
            x, y = next_f(), next_f()
            if cmd == "m":
                cx += x
                cy += y
            else:
                cx, cy = x, y
            sx, sy = cx, cy
            cur_pts.append((cx * scale, cy * scale))
            cmd = "l" if cmd == "m" else "L"
        elif cmd in ("L", "l"):
            x, y = next_f(), next_f()
            if cmd == "l":
                cx += x
                cy += y
            else:
                cx, cy = x, y
            cur_pts.append((cx * scale, cy * scale))
        elif cmd in ("H", "h"):
            x = next_f()
            cx = cx + x if cmd == "h" else x
            cur_pts.append((cx * scale, cy * scale))
        elif cmd in ("V", "v"):
            y = next_f()
            cy = cy + y if cmd == "v" else y
            cur_pts.append((cx * scale, cy * scale))
        elif cmd in ("Q", "q"):
            x1, y1, x2, y2 = next_f(), next_f(), next_f(), next_f()
            if cmd == "q":
                x1 += cx; y1 += cy; x2 += cx; y2 += cy
            p0x, p0y = cx, cy
            for step in range(1, 17):
                t = step / 16.0
                px = (1 - t) ** 2 * p0x + 2 * (1 - t) * t * x1 + t ** 2 * x2
                py = (1 - t) ** 2 * p0y + 2 * (1 - t) * t * y1 + t ** 2 * y2
                cur_pts.append((px * scale, py * scale))
            cx, cy = x2, y2
        elif cmd in ("C", "c"):
            x1, y1, x2, y2, x3, y3 = next_f(), next_f(), next_f(), next_f(), next_f(), next_f()
            if cmd == "c":
                x1 += cx; y1 += cy; x2 += cx; y2 += cy; x3 += cx; y3 += cy
            p0x, p0y = cx, cy
            for step in range(1, 21):
                t = step / 20.0
                px = (1 - t) ** 3 * p0x + 3 * (1 - t) ** 2 * t * x1 + 3 * (1 - t) * t ** 2 * x2 + t ** 3 * x3
                py = (1 - t) ** 3 * p0y + 3 * (1 - t) ** 2 * t * y1 + 3 * (1 - t) * t ** 2 * y2 + t ** 3 * y3
                cur_pts.append((px * scale, py * scale))
            cx, cy = x3, y3
        elif cmd in ("A", "a"):
            rx_a, ry_a, rot_a = next_f(), next_f(), next_f()
            fa_a, fs_a = int(round(next_f())), int(round(next_f()))
            x2_a, y2_a = next_f(), next_f()
            if cmd == "a":
                x2_a += cx
                y2_a += cy
            for px, py in arc_to_points(cx, cy, rx_a, ry_a, rot_a, fa_a, fs_a, x2_a, y2_a):
                cur_pts.append((px * scale, py * scale))
            cx, cy = x2_a, y2_a
        else:
            i += 1
    if cur_pts:
        subpaths.append((cur_pts, False))
    return subpaths


def render_svg_to_png(svg_path: Path, out_path: Path, out_size: int = 128):
    tree = ET.parse(svg_path)
    root = tree.getroot()
    vb = root.attrib.get("viewBox", "0 0 32 32").split()
    vb_w = float(vb[2]) if len(vb) >= 4 else 32.0
    S = out_size * 4  # 4x supersampling (512x512 -> 128x128)
    scale = S / vb_w

    canvas = Image.new("RGBA", (S, S), (0, 0, 0, 0))

    for elem in root.iter():
        tag = elem.tag.split("}")[-1]
        if tag in ("svg", "g", "defs", "title", "desc"):
            continue
        fill_op = float(elem.attrib.get("fill-opacity", elem.attrib.get("opacity", "1.0")))
        stroke_op = float(elem.attrib.get("stroke-opacity", elem.attrib.get("opacity", "1.0")))
        fill_col = parse_color(elem.attrib.get("fill"), fill_op)
        stroke_col = parse_color(elem.attrib.get("stroke"), stroke_op)
        stroke_w = max(1, int(round(float(elem.attrib.get("stroke-width", "2.0")) * scale)))

        layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)

        if tag == "polygon":
            pts = parse_points(elem.attrib.get("points", ""), scale)
            if len(pts) >= 3:
                if fill_col:
                    d.polygon(pts, fill=fill_col)
                if stroke_col:
                    draw_thick_polyline(d, pts, stroke_col, stroke_w, closed=True)
        elif tag == "polyline":
            pts = parse_points(elem.attrib.get("points", ""), scale)
            if stroke_col:
                draw_thick_polyline(d, pts, stroke_col, stroke_w, closed=False)
        elif tag == "line":
            x1 = float(elem.attrib.get("x1", 0)) * scale
            y1 = float(elem.attrib.get("y1", 0)) * scale
            x2 = float(elem.attrib.get("x2", 0)) * scale
            y2 = float(elem.attrib.get("y2", 0)) * scale
            if stroke_col:
                draw_thick_polyline(d, [(x1, y1), (x2, y2)], stroke_col, stroke_w, closed=False)
        elif tag == "circle":
            cx = float(elem.attrib.get("cx", 0)) * scale
            cy = float(elem.attrib.get("cy", 0)) * scale
            r = float(elem.attrib.get("r", 0)) * scale
            if fill_col:
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill_col)
            if stroke_col:
                d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=stroke_col, width=stroke_w)
        elif tag == "rect":
            x = float(elem.attrib.get("x", 0)) * scale
            y = float(elem.attrib.get("y", 0)) * scale
            w = float(elem.attrib.get("width", 0)) * scale
            h = float(elem.attrib.get("height", 0)) * scale
            rx = float(elem.attrib.get("rx", 0)) * scale
            if fill_col:
                if rx > 0:
                    d.rounded_rectangle([x, y, x + w, y + h], radius=rx, fill=fill_col)
                else:
                    d.rectangle([x, y, x + w, y + h], fill=fill_col)
            if stroke_col:
                if rx > 0:
                    d.rounded_rectangle([x, y, x + w, y + h], radius=rx, outline=stroke_col, width=stroke_w)
                else:
                    d.rectangle([x, y, x + w, y + h], outline=stroke_col, width=stroke_w)
        elif tag == "path":
            for pts, closed in parse_path_subpaths(elem.attrib.get("d", ""), scale):
                if fill_col and len(pts) >= 3:
                    d.polygon(pts, fill=fill_col)
                if stroke_col and len(pts) >= 2:
                    draw_thick_polyline(d, pts, stroke_col, stroke_w, closed=closed)

        canvas = Image.alpha_composite(canvas, layer)

    out = canvas.resize((out_size, out_size), Image.Resampling.LANCZOS)
    out.save(out_path, "PNG")


def main():
    PNG_DIR.mkdir(parents=True, exist_ok=True)
    DESKTOP_ICONS.mkdir(parents=True, exist_ok=True)
    svgs = sorted(SVG_DIR.glob("*.svg"))
    for svg in svgs:
        out_png = PNG_DIR / f"{svg.stem}.png"
        render_svg_to_png(svg, out_png, out_size=128)
        shutil.copy2(out_png, DESKTOP_ICONS / out_png.name)
    print(f"[OK] Rasterized {len(svgs)} mechanical SVG icons to {PNG_DIR} and staged to {DESKTOP_ICONS}")


if __name__ == "__main__":
    main()
