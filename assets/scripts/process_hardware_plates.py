#!/usr/bin/env python3
"""
Post-process bespoke Corsair hardware containers & Star emblem into lean,
razor-sharp 32-bit RGBA PNGs using uniform rim downscaling + seam-free
9-slice straight-channel expansion.
"""

from collections import deque
import json
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def exterior_white_mask(arr_rgb: np.ndarray, white_thresh: int = 232) -> np.ndarray:
    """BFS flood-fill strictly from image borders across near-white exterior pixels."""
    h, w, _ = arr_rgb.shape
    min_ch = arr_rgb.min(axis=2)
    is_white = min_ch >= white_thresh

    ext = np.zeros((h, w), dtype=bool)
    q = deque()

    for x in range(w):
        if is_white[0, x] and not ext[0, x]:
            ext[0, x] = True
            q.append((0, x))
        if is_white[h - 1, x] and not ext[h - 1, x]:
            ext[h - 1, x] = True
            q.append((h - 1, x))
    for y in range(h):
        if is_white[y, 0] and not ext[y, 0]:
            ext[y, 0] = True
            q.append((y, 0))
        if is_white[y, w - 1] and not ext[y, w - 1]:
            ext[y, w - 1] = True
            q.append((y, w - 1))

    while q:
        cy, cx = q.popleft()
        if cy > 0 and is_white[cy - 1, cx] and not ext[cy - 1, cx]:
            ext[cy - 1, cx] = True
            q.append((cy - 1, cx))
        if cy + 1 < h and is_white[cy + 1, cx] and not ext[cy + 1, cx]:
            ext[cy + 1, cx] = True
            q.append((cy + 1, cx))
        if cx > 0 and is_white[cy, cx - 1] and not ext[cy, cx - 1]:
            ext[cy, cx - 1] = True
            q.append((cy, cx - 1))
        if cx + 1 < w and is_white[cy, cx + 1] and not ext[cy, cx + 1]:
            ext[cy, cx + 1] = True
            q.append((cy, cx + 1))

    return ext


def compute_alpha_and_defringe(
    arr_rgb: np.ndarray,
    ext_mask: np.ndarray | None,
    lo: int = 10,
    hi: int = 62,
) -> tuple[np.ndarray, np.ndarray]:
    """Keep enclosed light interiors 100% opaque while defringing exterior edges."""
    min_ch = arr_rgb.min(axis=2).astype(np.float32)
    k = 255.0 / max(1, (hi - lo))
    ramp = np.clip(((255.0 - min_ch) - lo) * k, 0.0, 255.0).astype(np.uint8)

    if ext_mask is not None:
        ext_img = Image.fromarray((ext_mask.astype(np.uint8) * 255), mode="L")
        collar_outer = np.array(ext_img.filter(ImageFilter.MaxFilter(5))) > 0
        edge_band = collar_outer & (~ext_mask)
        alpha = np.where(ext_mask, 0, 255).astype(np.uint8)
        alpha[edge_band] = ramp[edge_band]
    else:
        alpha = ramp

    rgb_out = arr_rgb.astype(np.float32).copy()
    semi = (alpha > 0) & (alpha < 255)
    if np.any(semi):
        f = alpha[semi].astype(np.float32) / 255.0
        for c in range(3):
            rgb_out[semi, c] = np.clip((rgb_out[semi, c] - 255.0 * (1.0 - f)) / f, 0.0, 255.0)

    return rgb_out.astype(np.uint8), alpha


def flatten_reading_zone(
    arr_rgb: np.ndarray,
    alpha: np.ndarray,
    zone_frac: tuple[float, float, float, float],
    tol: int = 22,
) -> tuple[np.ndarray, tuple[int, int, int]]:
    """Level JPEG grain in the safe reading area without disturbing outer bezels."""
    h, w, _ = arr_rgb.shape
    ft, fr, fb, fl = zone_frac
    y0, y1 = int(h * ft), int(h * (1.0 - fb))
    x0, x1 = int(w * fl), int(w * (1.0 - fr))

    patch = arr_rgb[y0:y1, x0:x1]
    med = np.median(patch.reshape(-1, 3), axis=0).astype(np.uint8)
    flat = (int(med[0]), int(med[1]), int(med[2]))

    flat_arr = np.zeros_like(arr_rgb)
    flat_arr[:, :] = flat

    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rectangle([x0, y0, x1, y1], fill=255)
    mask_blur = np.array(mask.filter(ImageFilter.GaussianBlur(6)), dtype=np.float32) / 255.0

    diff = np.abs(arr_rgb.astype(np.int16) - np.array(flat, dtype=np.int16)).max(axis=2)
    sim = np.clip(1.0 - np.maximum(0, diff - tol // 2) / max(1, tol // 2), 0.0, 1.0)
    weight = mask_blur * sim * (alpha > 240).astype(np.float32)

    blended = arr_rgb.astype(np.float32) * (1.0 - weight[..., None]) + flat_arr.astype(np.float32) * weight[..., None]
    return np.clip(blended, 0, 255).astype(np.uint8), flat


def expand_axis_1d(img: Image.Image, target_len: int, bands: list[tuple[float, float]], axis: int) -> Image.Image:
    """
    Expand image along axis (0=horizontal/width, 1=vertical/height) by stretching
    only the specified straight-bezel fractional band(s), leaving corners & hardware 1:1.
    """
    w, h = img.size
    cur_len = w if axis == 0 else h
    extra = target_len - cur_len
    if extra <= 0 or not bands:
        return img

    # Convert fractional bands to sorted non-overlapping pixel intervals
    pix_bands = []
    for f0, f1 in bands:
        p0 = max(1, min(cur_len - 2, int(round(cur_len * f0))))
        p1 = max(p0 + 2, min(cur_len - 1, int(round(cur_len * f1))))
        pix_bands.append((p0, p1))
    pix_bands.sort()

    # Distribute extra pixels evenly across bands
    per_band = [extra // len(pix_bands)] * len(pix_bands)
    for i in range(extra % len(pix_bands)):
        per_band[i] += 1

    out = Image.new("RGBA", (target_len, h) if axis == 0 else (w, target_len), (0, 0, 0, 0))
    src_pos = 0
    dst_pos = 0
    for (p0, p1), add_px in zip(pix_bands, per_band):
        # Copy unstretched segment before band
        if p0 > src_pos:
            seg = img.crop((src_pos, 0, p0, h) if axis == 0 else (0, src_pos, w, p0))
            out.paste(seg, (dst_pos, 0) if axis == 0 else (0, dst_pos))
            dst_pos += (p0 - src_pos)
        # Stretch straight band
        new_band_len = (p1 - p0) + add_px
        band_crop = img.crop((p0, 0, p1, h) if axis == 0 else (0, p0, w, p1))
        band_resized = band_crop.resize(
            (new_band_len, h) if axis == 0 else (w, new_band_len),
            Image.Resampling.LANCZOS,
        )
        out.paste(band_resized, (dst_pos, 0) if axis == 0 else (0, dst_pos))
        dst_pos += new_band_len
        src_pos = p1

    # Copy remaining unstretched tail
    if src_pos < cur_len:
        tail = img.crop((src_pos, 0, cur_len, h) if axis == 0 else (0, src_pos, w, cur_len))
        out.paste(tail, (dst_pos, 0) if axis == 0 else (0, dst_pos))

    return out


def slim_9slice_frame(
    rgba: Image.Image,
    dst_w: int,
    dst_h: int,
    rim_scale: float,
    x_bands: list[tuple[float, float]],
    y_bands: list[tuple[float, float]],
) -> Image.Image:
    """
    Uniformly shrink the illustrated hardware frame by rim_scale so borders,
    rivets, LEDs, latches, and bullet craters become crisp & lean, then expand
    only the clean straight-bezel horizontal and vertical channels to dst_w x dst_h.
    """
    sw, sh = rgba.size
    uw = max(20, int(round(sw * rim_scale)))
    uh = max(20, int(round(sh * rim_scale)))
    slim = rgba.resize((uw, uh), Image.Resampling.LANCZOS)
    slim = expand_axis_1d(slim, dst_w, x_bands, axis=0)
    slim = expand_axis_1d(slim, dst_h, y_bands, axis=1)
    return slim


def process_asset_item(cfg: dict, raw_dir: str, out_dir: str) -> dict:
    in_path = os.path.join(raw_dir, cfg["raw"])
    out_path = os.path.join(out_dir, cfg["out"])
    img = Image.open(in_path).convert("RGB")
    arr = np.array(img, dtype=np.uint8)

    if cfg.get("global_white_key"):
        rgb_clean, alpha = compute_alpha_and_defringe(arr, None, lo=14, hi=75)
    else:
        ext = exterior_white_mask(arr, white_thresh=cfg.get("white_thresh", 232))
        rgb_clean, alpha = compute_alpha_and_defringe(arr, ext, lo=10, hi=62)

    ys, xs = np.where(alpha > 12)
    y_min, y_max = int(ys.min()), int(ys.max()) + 1
    x_min, x_max = int(xs.min()), int(xs.max()) + 1
    rgb_crop = rgb_clean[y_min:y_max, x_min:x_max]
    alpha_crop = alpha[y_min:y_max, x_min:x_max]

    flat_hex = None
    if cfg.get("safe_frac"):
        rgb_crop, flat_rgb = flatten_reading_zone(
            rgb_crop,
            alpha_crop,
            zone_frac=cfg["safe_frac"],
            tol=cfg.get("tol", 22),
        )
        flat_hex = f"#{flat_rgb[0]:02X}{flat_rgb[1]:02X}{flat_rgb[2]:02X}"

    rgba = Image.fromarray(np.dstack([rgb_crop, alpha_crop]), mode="RGBA")
    if cfg.get("slim_9slice"):
        s = cfg["slim_9slice"]
        rgba = slim_9slice_frame(
            rgba,
            dst_w=s["dst_w"],
            dst_h=s["dst_h"],
            rim_scale=s["rim_scale"],
            x_bands=s["x_bands"],
            y_bands=s["y_bands"],
        )

    os.makedirs(out_dir, exist_ok=True)
    rgba.save(out_path, optimize=True)
    cw, ch = rgba.size
    return {
        "name": cfg["out"],
        "width": cw,
        "height": ch,
        "aspect": round(cw / float(ch), 3),
        "flat_hex": flat_hex,
    }


def make_proof(out_dir: str, bg_path: str, proof_path: str, metas: list[dict]) -> None:
    W, H = 1900, 1280
    canvas = Image.new("RGB", (W, H), (238, 243, 249))
    if os.path.exists(bg_path):
        bg = Image.open(bg_path).convert("RGB")
        sc = max(W / bg.width, H / bg.height)
        bw, bh = int(bg.width * sc), int(bg.height * sc)
        bg = bg.resize((bw, bh), Image.Resampling.LANCZOS)
        canvas.paste(bg, ((W - bw) // 2, (H - bh) // 2))
        veil = Image.new("RGBA", (W, H), (242, 247, 253, 145))
        canvas = Image.alpha_composite(canvas.convert("RGBA"), veil).convert("RGB")

    by_name = {m["name"]: m for m in metas}
    draw = ImageDraw.Draw(canvas)

    ban = Image.open(os.path.join(out_dir, "banner_spaceship_hull.png")).convert("RGBA")
    bs = 1760 / ban.width
    ban_r = ban.resize((1760, int(ban.height * bs)), Image.Resampling.LANCZOS)
    canvas.paste(ban_r, (70, 50), ban_r)
    draw.text((70, 26), f"banner_spaceship_hull.png ({ban.width}x{ban.height})", fill=(11, 25, 46))

    star = Image.open(os.path.join(out_dir, "icon_corsair_star.png")).convert("RGBA")
    st_ban = star.resize((142, 127), Image.Resampling.LANCZOS)
    canvas.paste(st_ban, (132, 50 + (ban_r.height - 127) // 2), st_ban)

    slots = [
        ("panel_hull_breach_callout.png", 70, 310, 840),
        ("panel_rugged_datapad.png", 980, 310, 840),
        ("panel_bulkhead_gm.png", 980, 680, 840),
    ]
    for fname, sx, sy, sw in slots:
        im = Image.open(os.path.join(out_dir, fname)).convert("RGBA")
        sh = int(round(im.height * (sw / im.width)))
        im_r = im.resize((sw, sh), Image.Resampling.LANCZOS)
        canvas.paste(im_r, (sx, sy), im_r)
        m = by_name[fname]
        draw.text((sx, sy - 22), f"{fname} ({m['width']}x{m['height']} | aspect {m['aspect']} | {m['flat_hex']})", fill=(11, 25, 46))

    os.makedirs(os.path.dirname(proof_path), exist_ok=True)
    canvas.save(proof_path)
    print(f"Saved proof: {proof_path}")


def main():
    root = r"c:\Users\csisz\IdeaProjects\corsair"
    raw_dir = os.path.join(root, "assets", "images", "hardware", "raw")
    out_dir = os.path.join(root, "assets", "images", "hardware")
    bg_path = os.path.join(root, "assets", "images", "backgrounds", "bg_sphere.jfif")
    proof_path = os.path.join(root, "affinity", "previews", "corsair_hardware_proof.png")

    configs = [
        {
            "raw": "icon_corsair_star_raw.png",
            "out": "icon_corsair_star.png",
            "global_white_key": True,
        },
        {
            "raw": "banner_spaceship_hull_raw.png",
            "out": "banner_spaceship_hull.png",
            "safe_frac": (0.20, 0.14, 0.20, 0.12),
            "slim_9slice": {
                "dst_w": 2160,
                "dst_h": 228,
                "rim_scale": 0.42,
                "x_bands": [(0.44, 0.52)],
                "y_bands": [(0.47, 0.53)],
            },
            "white_thresh": 230,
            "tol": 22,
        },
        {
            "raw": "panel_hull_breach_callout_raw.png",
            "out": "panel_hull_breach_callout.png",
            "safe_frac": (0.20, 0.14, 0.20, 0.14),
            "slim_9slice": {
                "dst_w": 1045,
                "dst_h": 355,
                "rim_scale": 0.40,
                "x_bands": [(0.44, 0.56)],
                "y_bands": [(0.46, 0.54)],
            },
            "white_thresh": 230,
            "tol": 22,
        },
        {
            "raw": "panel_rugged_datapad_raw.png",
            "out": "panel_rugged_datapad.png",
            "safe_frac": (0.18, 0.14, 0.16, 0.14),
            "slim_9slice": {
                "dst_w": 1045,
                "dst_h": 435,
                "rim_scale": 0.36,
                "x_bands": [(0.45, 0.53)],
                "y_bands": [(0.725, 0.755)],
            },
            "white_thresh": 235,
            "tol": 18,
        },
        {
            "raw": "panel_bulkhead_gm_raw.png",
            "out": "panel_bulkhead_gm.png",
            "safe_frac": (0.22, 0.14, 0.22, 0.14),
            "slim_9slice": {
                "dst_w": 1045,
                "dst_h": 315,
                "rim_scale": 0.34,
                "x_bands": [(0.45, 0.52)],
                "y_bands": [(0.38, 0.41), (0.585, 0.615)],
            },
            "white_thresh": 235,
            "tol": 18,
        },
    ]

    metas = [process_asset_item(cfg, raw_dir, out_dir) for cfg in configs]
    print(json.dumps(metas, indent=2))
    make_proof(out_dir, bg_path, proof_path, metas)


if __name__ == "__main__":
    main()
