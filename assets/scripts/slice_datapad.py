#!/usr/bin/env python3
"""
Slices `assets/images/hardware/panel_rugged_datapad.png` (1045x435) into 3 clean
horizontal strips (`datapad_top.png`, `datapad_mid.png`, `datapad_bot.png`) so
1-column play examples of ANY height render with crisp, undistorted top/bottom
hardware bezels in Affinity Publisher.
"""

import os
import shutil
from pathlib import Path
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parents[2]
SRC = REPO_ROOT / "assets" / "images" / "hardware" / "panel_rugged_datapad.png"
OUT_DIR = REPO_ROOT / "assets" / "images" / "hardware" / "slices"
DESKTOP_ASSETS = Path(os.environ["USERPROFILE"]) / "Desktop" / "corsair_generated_assets"


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    DESKTOP_ASSETS.mkdir(parents=True, exist_ok=True)
    im = Image.open(SRC).convert("RGBA")
    w, h = im.size  # 1045 x 435

    slices = {
        "datapad_top.png": im.crop((0, 0, w, 106)),
        "datapad_mid.png": im.crop((0, 228, w, 258)),
        "datapad_bot.png": im.crop((0, 350, w, h)),
    }
    for name, crop in slices.items():
        p = OUT_DIR / name
        crop.save(p, "PNG")
        shutil.copy2(p, DESKTOP_ASSETS / name)
        print(f"[OK] Saved {name} ({crop.size[0]}x{crop.size[1]})")


if __name__ == "__main__":
    main()
