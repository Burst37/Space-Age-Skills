"""Asset prep helpers for lookbook-ad-director.

Usage examples:
  python asset_prep.py convert in.avif out.jpg
  python asset_prep.py crop grid.jpg out.jpg 25 25 950 950 1920      # box in display coords + display width
  python asset_prep.py blank_tab shoe.webp out.jpg                   # fill red brand tabs, keep laces
  python asset_prep.py inpaint img.jpg out.jpg x0 y0 x1 y1 [dark|light]  # remove a signature/logo stroke-by-stroke
  python asset_prep.py cover img.jpg out.jpg "x,y x,y x,y ..."       # flat patch over an area (moderation), then edit with Seedream
  python asset_prep.py hue img.jpg out.jpg 0.42 0.62 0.095            # shift hue band (0-1) to a new hue (blue lights -> amber)
Always look at the output before uploading.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def convert(src, out):
    Image.open(src).convert("RGB").save(out, quality=95)


def crop(src, out, x0, y0, x1, y1, display_w):
    im = Image.open(src).convert("RGB")
    s = im.width / float(display_w)
    im.crop(tuple(int(v * s) for v in (x0, y0, x1, y1))).save(out, quality=95)


def blank_tab(src, out):
    a = np.array(Image.open(src).convert("RGB")).astype(int)
    orig = a.copy()
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    red = (r > 140) & (g < 90) & (b < 90) & (r - g > 80)
    H, W = red.shape
    for x0, x1 in [(0, W // 2), (W // 2, W)]:
        ys, xs = np.where(red[:, x0:x1])
        if len(ys) < 30:
            continue
        xs = xs + x0
        y0, y1 = np.percentile(ys, [1, 99]).astype(int)
        xa, xb = np.percentile(xs, [1, 99]).astype(int)
        ya, yb = max(y0 - 2, 0), min(y1 + 3, H)
        xl, xr = max(xa - 1, 0), min(xb + 2, W)
        # Fill colour = surrounding material: median of non-red pixels in a 4 px ring.
        ring = np.zeros_like(red)
        ring[max(ya - 4, 0):yb + 4, max(xl - 4, 0):xr + 4] = True
        ring[ya:yb, xl:xr] = False
        col = np.median(orig[ring & ~red], axis=0)
        # Laces are judged from pixels inside the tab: bright non-red pixels stay.
        lace = (orig[ya:yb, xl:xr].mean(axis=2) > 200) & ~red[ya:yb, xl:xr]
        a[ya:yb, xl:xr][~lace] = col
    Image.fromarray(a.astype("uint8")).save(out, quality=95)


def inpaint(src, out, x0, y0, x1, y1, mode="dark"):
    import cv2
    im = cv2.imread(src)
    g = cv2.cvtColor(im[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY)
    m = np.zeros(im.shape[:2], np.uint8)
    m[y0:y1, x0:x1] = ((g < 105) if mode == "dark" else (g > 185)).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=2)
    cv2.imwrite(out, cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA), [cv2.IMWRITE_JPEG_QUALITY, 95])


def cover(src, out, pts, rgb=(226, 222, 228)):
    im = Image.open(src).convert("RGB")
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(3))
    im.paste(Image.new("RGB", im.size, rgb), (0, 0), mask)
    im.save(out, quality=95)


def hue(src, out, lo, hi, new_h):
    import matplotlib.colors as mc
    a = np.asarray(Image.open(src).convert("RGB")).astype(float) / 255
    hsv = mc.rgb_to_hsv(a)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    m = (h > lo) & (h < hi) & (s > 0.18) & (v > 0.25)
    w = np.clip((s - 0.18) / 0.25, 0, 1) * m
    hsv2 = hsv.copy()
    hsv2[..., 0] = np.where(m, new_h, h)
    res = a * (1 - w[..., None]) + mc.hsv_to_rgb(hsv2) * w[..., None]
    Image.fromarray((res * 255).astype("uint8")).save(out, quality=95)


if __name__ == "__main__":
    cmd, *args = sys.argv[1:]
    if cmd == "convert":
        convert(*args)
    elif cmd == "crop":
        crop(args[0], args[1], *map(float, args[2:7]))
    elif cmd == "blank_tab":
        blank_tab(*args)
    elif cmd == "inpaint":
        inpaint(args[0], args[1], *map(int, args[2:6]), *(args[6:7] or ["dark"]))
    elif cmd == "cover":
        pts = [tuple(map(float, p.split(","))) for p in args[2].split()]
        cover(args[0], args[1], pts)
    elif cmd == "hue":
        hue(args[0], args[1], *map(float, args[2:5]))
    else:
        sys.exit(__doc__)
