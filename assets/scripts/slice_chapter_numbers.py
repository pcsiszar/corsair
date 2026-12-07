#!/usr/bin/env python3
"""
Slice the generated metallic yellow-gold 0-9 numeral sprite sheet into crisp
32-bit RGBA individual digits (0.png..9.png) and assemble chapter numbers
chapter_00.png through chapter_15.png (matching the Corsair Star gold palette).
"""

import argparse
import os
import numpy as np
from PIL import Image, ImageDraw


def key_white_and_defringe(arr_rgb: np.ndarray, lo: int = 12, hi: int = 62) -> Image.Image:
    """Global white keying (keys exterior AND inner counters of 0,4,6,8,9) with white-halo defringing."""
    min_ch = arr_rgb.min(axis=2).astype(np.float32)
    k = 255.0 / max(1, (hi - lo))
    alpha = np.clip(((255.0 - min_ch) - lo) * k, 0.0, 255.0).astype(np.uint8)

    rgb_out = arr_rgb.astype(np.float32).copy()
    semi = (alpha > 0) & (alpha < 255)
    if np.any(semi):
        f = alpha[semi].astype(np.float32) / 255.0
        for c in range(3):
            rgb_out[semi, c] = np.clip((rgb_out[semi, c] - 255.0 * (1.0 - f)) / f, 0.0, 255.0)

    return Image.fromarray(np.dstack([rgb_out.astype(np.uint8), alpha]), mode="RGBA")


def find_5_segments(mask_1d: np.ndarray, min_gap: int = 12, min_width: int = 20) -> list[tuple[int, int]]:
    """Find contiguous non-empty intervals along an axis, merging micro-gaps < min_gap."""
    idx = np.where(mask_1d)[0]
    if len(idx) == 0:
        return []
    segs = []
    start = int(idx[0])
    prev = int(idx[0])
    for v in idx[1:]:
        v = int(v)
        if v - prev > min_gap:
            if prev - start + 1 >= min_width:
                segs.append((start, prev + 1))
            start = v
        prev = v
    if prev - start + 1 >= min_width:
        segs.append((start, prev + 1))
    return segs


def shift_to_corsair_orange(rgba: Image.Image) -> Image.Image:
    """Shift yellow-gold metal pixels warmer into Corsair Blaze-Amber Orange while keeping black ink crisp."""
    arr = np.array(rgba, dtype=np.float32)
    r, g, b, a = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]
    warm = (a > 0) & ((r - b) > 18.0) & (r > 36.0)
    r_new = np.where(warm, np.clip(r * 1.04, 0, 255), r)
    g_new = np.where(warm, np.clip(g * 0.72, 0, 255), g)
    b_new = np.where(warm, np.clip(b * 0.48, 0, 255), b)
    out = np.dstack([r_new, g_new, b_new, a]).astype(np.uint8)
    return Image.fromarray(out, mode="RGBA")


def slice_digits(sheet_path: str, out_root: str, target_h: int = 260, kerning_px: int = 16) -> None:
    img = Image.open(sheet_path).convert("RGB")
    arr = np.array(img, dtype=np.uint8)
    rgba = shift_to_corsair_orange(key_white_and_defringe(arr, lo=12, hi=62))
    alpha = np.array(rgba)[:, :, 3] > 24

    # Split into 2 horizontal rows via vertical projection
    row_proj = alpha.any(axis=1)
    row_segs = find_5_segments(row_proj, min_gap=18, min_width=40)
    if len(row_segs) != 2:
        # Fallback to midpoint split if rows are unusually close
        h = alpha.shape[0]
        row_segs = [(0, h // 2), (h // 2, h)]

    digits_dir = os.path.join(out_root, "digits")
    os.makedirs(digits_dir, exist_ok=True)

    digit_imgs: dict[str, Image.Image] = {}
    row_labels = [["0", "1", "2", "3", "4"], ["5", "6", "7", "8", "9"]]

    for r_idx, (ry0, ry1) in enumerate(row_segs):
        row_alpha = alpha[ry0:ry1, :]
        col_segs = find_5_segments(row_alpha.any(axis=0), min_gap=14, min_width=24)
        if len(col_segs) != 5:
            raise RuntimeError(f"Expected 5 digits in row {r_idx}, found {len(col_segs)}: {col_segs}")
        for c_idx, (cx0, cx1) in enumerate(col_segs):
            sub_a = alpha[ry0:ry1, cx0:cx1]
            ys, xs = np.where(sub_a)
            y0, y1 = ry0 + int(ys.min()), ry0 + int(ys.max()) + 1
            x0, x1 = cx0 + int(xs.min()), cx0 + int(xs.max()) + 1
            crop = rgba.crop((x0, y0, x1, y1))
            # Normalize uniformly to target_h
            sc = target_h / float(crop.height)
            nw = max(1, int(round(crop.width * sc)))
            norm = crop.resize((nw, target_h), Image.Resampling.LANCZOS)
            d_char = row_labels[r_idx][c_idx]
            norm.save(os.path.join(digits_dir, f"{d_char}.png"), optimize=True)
            digit_imgs[d_char] = norm
            print(f"Digit {d_char}: {norm.size[0]}x{norm.size[1]}")

    # Assemble chapter_00.png through chapter_15.png
    chapter_imgs: list[tuple[str, Image.Image]] = []
    for n in range(16):
        s = f"{n:02d}"
        d1, d2 = digit_imgs[s[0]], digit_imgs[s[1]]
        tw = d1.width + kerning_px + d2.width
        comp = Image.new("RGBA", (tw, target_h), (0, 0, 0, 0))
        comp.paste(d1, (0, 0), d1)
        comp.paste(d2, (d1.width + kerning_px, 0), d2)
        out_fp = os.path.join(out_root, f"chapter_{s}.png")
        comp.save(out_fp, optimize=True)
        chapter_imgs.append((s, comp))
        print(f"Assembled chapter_{s}.png: {tw}x{target_h}")

    # Build visual proof on deep hull navy (#0B192E) alongside Corsair Star
    proof_path = r"c:\Users\csisz\IdeaProjects\corsair\affinity\previews\chapter_numbers_00_15_proof.png"
    pw, ph = 1800, 920
    proof = Image.new("RGBA", (pw, ph), (11, 25, 46, 255))
    star_fp = r"c:\Users\csisz\IdeaProjects\corsair\assets\images\hardware\icon_corsair_star.png"
    if os.path.exists(star_fp):
        st = Image.open(star_fp).convert("RGBA")
        sh = 140
        sw = int(round(sh * (st.width / st.height)))
        st_r = st.resize((sw, sh), Image.Resampling.LANCZOS)
        proof.paste(st_r, (48, 36), st_r)

    draw = ImageDraw.Draw(proof)
    draw.text((225, 92), "CORSAIR CHAPTER NUMBER ART ASSETS (00 - 15) — CORSAIR BLAZE ORANGE", fill=(242, 112, 22, 255))

    cols, rows = 4, 4
    cell_w, cell_h = 420, 170
    for idx, (s, cim) in enumerate(chapter_imgs):
        r, c = divmod(idx, cols)
        cx = 60 + c * cell_w
        cy = 205 + r * cell_h
        sc = 128.0 / cim.height
        rw, rh = int(round(cim.width * sc)), 128
        cr = cim.resize((rw, rh), Image.Resampling.LANCZOS)
        proof.paste(cr, (cx, cy), cr)
        draw.text((cx + rw + 14, cy + 52), f"chapter_{s}.png", fill=(160, 190, 220, 255))

    proof.convert("RGB").save(proof_path)
    print(f"Saved proof: {proof_path}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--input", "-i", required=True)
    p.add_argument("--out", "-o", default=r"c:\Users\csisz\IdeaProjects\corsair\assets\images\hardware\chapters")
    args = p.parse_args()
    slice_digits(args.input, args.out)
