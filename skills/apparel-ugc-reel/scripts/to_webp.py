#!/usr/bin/env python3
"""Center-crop stills to 16:9 (or 9:16 with --portrait) and save 4K WebP next to each input.
usage: python3 to_webp.py [--portrait] kf/*.png"""
import sys
from PIL import Image

args = sys.argv[1:]
portrait = "--portrait" in args
size = (2160, 3840) if portrait else (3840, 2160)
for f in (a for a in args if a != "--portrait"):
    im = Image.open(f).convert("RGB")
    w, h = im.size
    tw = round(h * size[0] / size[1])
    if tw <= w:
        im = im.crop(((w - tw) // 2, 0, (w - tw) // 2 + tw, h))
    else:
        th = round(w * size[1] / size[0])
        im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th))
    im = im.resize(size, Image.LANCZOS)
    assert im.size == size
    out = f.rsplit(".", 1)[0] + ".webp"
    im.save(out, "WEBP", quality=90, method=6)
    print(out, im.size)
