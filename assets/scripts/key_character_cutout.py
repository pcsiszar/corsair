#!/usr/bin/env python3
"""
Keys a pure-white-background character illustration into a clean 32-bit RGBA
transparent PNG, preserving internal highlights (eyes, armor speculars,
lightning cores) and outer translucent lightning/steam glow, and computes a
smoothed left-edge silhouette contour for Affinity Publisher PolyCurve text wrap.
"""

import json
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image


def key_white_character(src_path: Path, out_png: Path, preview_path: Path | None = None, contour_json: Path | None = None):
    img = Image.open(src_path).convert("RGB")
    arr = np.asarray(img, dtype=np.float32)  # (H, W, 3) in 0..255
    H, W, _ = arr.shape

    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
    max_c = np.maximum(np.maximum(r, g), b)
    min_c = np.minimum(np.minimum(r, g), b)
    sat = max_c - min_c

    # 1. Identify pure/near-white background seeds connected to the image border.
    # Also include enclosed pure-white gaps (between cable & torso, between legs)
    # by checking low-saturation, very high luminance regions.
    # For lightning glow (blue-violet tint on white): max_c ~ 255, min_c < 245 -> sat > 10!
    # So we use a two-stage approach:
    #   Stage A: Flood-fill from border through pixels where min_c >= 238 and sat <= 18
    #            to get the definite exterior background mask.
    #   Stage B: Also catch enclosed pure-white holes (min_c >= 246 and sat <= 8)
    #            whose connected component area >= 120 px (protects eyes/teeth/small highlights!).
    bg_candidate = (min_c >= 235) & (sat <= 22)
    exterior = np.zeros((H, W), dtype=bool)
    q = deque()
    for x in range(W):
        if bg_candidate[0, x]:
            exterior[0, x] = True
            q.append((0, x))
        if bg_candidate[H - 1, x]:
            exterior[H - 1, x] = True
            q.append((H - 1, x))
    for y in range(H):
        if bg_candidate[y, 0] and not exterior[y, 0]:
            exterior[y, 0] = True
            q.append((y, 0))
        if bg_candidate[y, W - 1] and not exterior[y, W - 1]:
            exterior[y, W - 1] = True
            q.append((y, W - 1))

    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < H and 0 <= nx < W and not exterior[ny, nx] and bg_candidate[ny, nx]:
                exterior[ny, nx] = True
                q.append((ny, nx))

    # Stage B: Find large enclosed pure-white pockets (e.g. inside the loop of the orange cable)
    hole_cand = (min_c >= 244) & (sat <= 12) & (~exterior)
    visited = np.zeros((H, W), dtype=bool)
    ys, xs = np.where(hole_cand)
    for sy, sx in zip(ys, xs):
        if visited[sy, sx]:
            continue
        comp = []
        hq = deque([(sy, sx)])
        visited[sy, sx] = True
        while hq:
            cy, cx = hq.popleft()
            comp.append((cy, cx))
            for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                if 0 <= ny < H and 0 <= nx < W and not visited[ny, nx] and hole_cand[ny, nx]:
                    visited[ny, nx] = True
                    hq.append((ny, nx))
        if len(comp) >= 180:
            for cy, cx in comp:
                exterior[cy, cx] = True

    # 2. Dilate the exterior mask by a halo ring (up to 18 px) where pixels are
    #    light-colored glow/steam/anti-aliasing blended onto white (min_c >= 165).
    #    Inside this halo ring, compute alpha directly from how far the pixel is
    #    from pure white (alpha_from_white), and un-premultiply the white background!
    #    Every pixel OUTSIDE this halo ring (deep inside the character) stays alpha = 1.0!
    halo = exterior.copy()
    frontier = exterior.copy()
    for _ in range(18):
        nxt = np.zeros((H, W), dtype=bool)
        nxt[:-1, :] |= frontier[1:, :]
        nxt[1:, :] |= frontier[:-1, :]
        nxt[:, :-1] |= frontier[:, 1:]
        nxt[:, 1:] |= frontier[:, :-1]
        # Only expand halo through light-tinted glow / anti-aliased edge pixels
        # (never cross dark ink outlines where min_c < 145)
        nxt &= (~halo) & (min_c >= 145)
        if not nxt.any():
            break
        halo |= nxt
        frontier = nxt

    # Build alpha channel
    alpha = np.ones((H, W), dtype=np.float32)
    alpha[exterior] = 0.0

    # For halo ring pixels (not exterior), compute smooth alpha from white distance
    halo_only = halo & (~exterior)
    dist_from_white = 255.0 - min_c  # 0 for white, up to 110+ for colored glow
    # Smoothly map dist_from_white in [6, 95] -> alpha in [0, 1]
    halo_alpha = np.clip((dist_from_white - 6.0) / 80.0, 0.0, 1.0)
    alpha[halo_only] = halo_alpha[halo_only]

    # Defringe / un-premultiply white background in semi-transparent halo pixels:
    # C_obs = a * C_fg + (1 - a) * 255  =>  C_fg = (C_obs - (1 - a) * 255) / a
    out_rgb = arr.copy()
    semi = halo_only & (alpha > 0.02) & (alpha < 0.995)
    a_safe = np.maximum(alpha[semi], 0.08)[:, None]
    out_rgb[semi] = np.clip((arr[semi] - (1.0 - alpha[semi, None]) * 255.0) / a_safe, 0.0, 255.0)
    out_rgb[alpha <= 0.02] = 0.0
    alpha[alpha <= 0.02] = 0.0

    rgba = np.dstack([out_rgb, alpha * 255.0]).astype(np.uint8)

    # 3. Auto-crop to tight non-transparent bounding box (+8px padding)
    nz = np.where(rgba[:, :, 3] > 12)
    y0 = max(0, int(nz[0].min()) - 8)
    y1 = min(H, int(nz[0].max()) + 9)
    x0 = max(0, int(nz[1].min()) - 8)
    x1 = min(W, int(nz[1].max()) + 9)
    cropped = rgba[y0:y1, x0:x1]
    cH, cW, _ = cropped.shape

    out_png.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(cropped, mode="RGBA").save(out_png)
    print(f"[OK] Saved transparent cutout: {out_png} ({cW}x{cH})")

    # 4. Compute normalized left-edge and right-edge silhouette contour (24 bands)
    if contour_json is not None:
        bands = 24
        left_pts = []
        right_pts = []
        a_mask = cropped[:, :, 3] > 28
        for bi in range(bands):
            by0 = int(bi * cH / bands)
            by1 = max(by0 + 1, int((bi + 1) * cH / bands))
            band_mask = a_mask[by0:by1, :]
            cols = np.where(band_mask.any(axis=0))[0]
            if len(cols) > 0:
                lx = float(cols.min()) / cW
                rx = float(cols.max()) / cW
            else:
                lx = 0.5
                rx = 0.5
            left_pts.append({"y0": bi / bands, "y1": (bi + 1) / bands, "left": round(lx, 4), "right": round(rx, 4)})
        contour_json.parent.mkdir(parents=True, exist_ok=True)
        contour_json.write_text(json.dumps({"width": cW, "height": cH, "bands": left_pts}, indent=2), encoding="utf-8")
        print(f"[OK] Saved contour JSON: {contour_json}")

    # 5. Optional visual QA composite over Specimen L glacier veil background
    if preview_path is not None:
        bg = Image.new("RGBA", (cW + 80, cH + 80), (235, 242, 250, 255))
        fg = Image.fromarray(cropped, mode="RGBA")
        bg.alpha_composite(fg, (40, 40))
        preview_path.parent.mkdir(parents=True, exist_ok=True)
        bg.convert("RGB").save(preview_path, quality=92)
        print(f"[OK] Saved cutout QA preview: {preview_path}")


if __name__ == "__main__":
    src = Path(r"C:\Users\csisz\.gemini\antigravity\brain\6a98ab66-168c-4a43-9402-54ec280f3bfc\the_conduit_speedpaint_ponytail_1797368708956.jpg")
    out_png = Path(r"c:\Users\csisz\IdeaProjects\corsair\assets\images\classes\class_conduit_cutout.png")
    preview = Path(r"c:\Users\csisz\IdeaProjects\corsair\affinity\previews\conduit_cutout_qa.jpg")
    contour = Path(r"c:\Users\csisz\IdeaProjects\corsair\assets\images\classes\class_conduit_contour.json")
    key_white_character(src, out_png, preview, contour)
