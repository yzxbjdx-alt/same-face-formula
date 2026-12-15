#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One Formula, Same Face — writes the entry text to /output/entry.txt."""

import os

ENTRY = """CHARACTER LOCK — Mara Venn, 34: long oval face, wide-set grey-green eyes, small scar through left brow, narrow nose, full lower lip, pores visible, black bob, blunt fringe 2cm above brows. Never change: face shape, eye spacing, scar side, hairline.
STYLE+LIGHT LOCK (paste verbatim): "35mm film still, muted teal-and-amber, fine grain, soft window key from camera-left 45°, warm rim light behind, low contrast, 3200K."
TEMPLATE: [STYLE+LIGHT LOCK] Mara Venn, 34, long oval face, wide-set grey-green eyes, scar through left brow, black bob with blunt fringe, [POSE], wearing [WARDROBE], in [SCENE], 50mm, eye-level.
SCENES (slots only): 1) seated, red wool coat, night train. 2) standing, yellow raincoat, harbour at dawn. 3) laughing, green silk shirt, crowded kitchen.
CHECKLIST — FAIL if: scar missing or on right brow; eyes closer/rounder than scene 1; fringe length changed; key light from right; palette saturated/neon; skin airbrushed. PASS = same woman, same film, same light, all three."""


def main():
    # UTF-8 matters here: the entry contains an em dash and a degree sign.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
