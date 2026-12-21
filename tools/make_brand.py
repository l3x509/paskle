"""Make every Paskle logo, icon and store graphic from the two source images in brand/source/.
Usage (from the repo root): python3 tools/make_brand.py        Needs: pillow, numpy, opencv-python.
Sources:  brand/source/paskle-icon-source.png  (app icon on a white page)
          brand/source/paskle-logo-source.png  (full logo with tagline on a white page)
Writes:
  brand/paskle-logo.png          full-colour logo, transparent background (light pages)
  brand/paskle-logo-dark.png     logo for dark backgrounds: blue parts white, gold kept
  brand/paskle-logo-header.png   dark-background logo without the tagline, for the app header
  brand/og-image.png             link-preview image (1024x500)
  icons/icon-192.png, icons/icon-512.png (rounded corners), icons/icon-maskable-512.png, icons/favicon.png
  android-app/assets/icon-only.png, icon-foreground.png, icon-background.png, splash.png, splash-dark.png
  android-app/store-assets/play-icon-512.png, feature-graphic.png
After it runs: cd android-app && npm run icons
Store screenshots (android-app/store-assets/screenshots) are separate; the website's install screenshots are smaller copies in brand/screens/."""
import os
import numpy as np, cv2
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
NAVY = (14, 24, 48)          # dark splash background, close to the app's dark theme

def load(rel): return np.array(Image.open(P(rel)).convert("RGB"))

def save(arr, rel):
    os.makedirs(os.path.dirname(P(rel)), exist_ok=True)
    Image.fromarray(arr).save(P(rel)); print("wrote", rel, arr.shape[1], "x", arr.shape[0])

def bbox(mask, pad=0):
    ys, xs = np.where(mask); h, w = mask.shape
    return max(0, ys.min() - pad), min(h, ys.max() + 1 + pad), max(0, xs.min() - pad), min(w, xs.max() + 1 + pad)

# ---------- the icon: a full-bleed square without the white corners ----------
def icon_square():
    src = load("brand/source/paskle-icon-source.png")
    ink = src.min(axis=2) < 235                                    # everything that is not the white page
    y0, y1, x0, x1 = bbox(ink); sq = src[y0:y1, x0:x1].copy()
    s = min(sq.shape[:2]); sq = cv2.resize(sq, (s, s), interpolation=cv2.INTER_AREA)
    # the white corners outside the rounded square: flood from each corner, then paint them with the nearby blue
    white = (sq.min(axis=2) >= 200).astype(np.uint8); outside = np.zeros((s + 2, s + 2), np.uint8)
    for cx, cy in ((0, 0), (s - 1, 0), (0, s - 1), (s - 1, s - 1)):
        if white[cy, cx]: cv2.floodFill(white, outside, (cx, cy), 2)
    hole = cv2.dilate((white == 2).astype(np.uint8) * 255, np.ones((9, 9), np.uint8))
    full = cv2.inpaint(cv2.cvtColor(sq, cv2.COLOR_RGB2BGR), hole, 25, cv2.INPAINT_TELEA)
    full = cv2.cvtColor(full, cv2.COLOR_BGR2RGB)
    e = int(s * 0.015)                                             # trim the thin rim the source draws around its square
    return cv2.resize(full[e:s - e, e:s - e], (s, s), interpolation=cv2.INTER_CUBIC)

def rounded(rgb, radius=0.2237):
    """The square with rounded, transparent corners (smooth edge)."""
    s = rgb.shape[0]; k = 4; S = s * k
    m = np.zeros((S, S), np.uint8); r = int(S * radius)
    cv2.rectangle(m, (r, 0), (S - r, S), 255, -1); cv2.rectangle(m, (0, r), (S, S - r), 255, -1)
    for cx, cy in ((r, r), (S - r, r), (r, S - r), (S - r, S - r)): cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
    a = cv2.resize(m, (s, s), interpolation=cv2.INTER_AREA)
    return np.dstack([rgb, a])

def padded(rgb, size, frac):
    """The square scaled to `frac` of a size x size canvas; the rest continues the background colours."""
    inner = int(round(size * frac)); small = cv2.resize(rgb, (inner, inner), interpolation=cv2.INTER_AREA)
    p0 = (size - inner) // 2; p1 = size - inner - p0
    return cv2.copyMakeBorder(small, p0, p1, p0, p1, cv2.BORDER_REPLICATE)

def resized(arr, size): return cv2.resize(arr, (size, size), interpolation=cv2.INTER_AREA)

# ---------- the logo: lift it off the white page ----------
def logo_layers():
    src = load("brand/source/paskle-logo-source.png").astype(np.float32)
    mn = src.min(axis=2)
    a = np.clip((250 - mn) / (250 - 30), 0, 1)                    # white page -> 0, ink -> 1, soft edges between
    safe = np.maximum(a, 1e-3)[..., None]
    col = np.clip((src - (1 - a[..., None]) * 255) / safe, 0, 255)   # colour without the white mixed in
    r, g, b = col[..., 0], col[..., 1], col[..., 2]
    gold = (r > 150) & (r - b > 90) & (g > 90)
    y0, y1, x0, x1 = bbox(a > 0.05, pad=6)
    crop = lambda arr: arr[y0:y1, x0:x1]
    alpha = (a * 255).astype(np.uint8)
    light = np.dstack([col.astype(np.uint8), alpha])
    dark_rgb = np.where(gold[..., None], col, 255).astype(np.uint8)
    dark = np.dstack([dark_rgb, alpha])
    # header: no tagline and no lower arc (both sit right of the book, below the letters)
    h, w = mn.shape; yy, xx = np.mgrid[0:h, 0:w]
    hdr_alpha = np.where((xx > w * 0.415) & (yy > h * 0.655), 0, alpha).astype(np.uint8)
    header = np.dstack([dark_rgb, hdr_alpha])
    hy0, hy1, hx0, hx1 = bbox(hdr_alpha > 12, pad=4)
    return crop(light), crop(dark), header[hy0:hy1, hx0:hx1]

def fit(rgba, width):
    h = int(round(rgba.shape[0] * width / rgba.shape[1]))
    return cv2.resize(rgba, (width, h), interpolation=cv2.INTER_AREA)

def on_canvas(rgba, W, H, bg, width):
    img = Image.new("RGB", (W, H), bg); lg = Image.fromarray(fit(rgba, width))
    img.paste(lg, ((W - lg.width) // 2, (H - lg.height) // 2), lg); return np.array(img)

def main():
    sq = icon_square()
    save(resized(sq, 512), "android-app/store-assets/play-icon-512.png")      # Play rounds the corners itself
    save(resized(rounded(sq), 512), "icons/icon-512.png")
    save(resized(rounded(sq), 192), "icons/icon-192.png")
    save(resized(rounded(sq), 64), "icons/favicon.png")
    save(padded(sq, 512, 0.80), "icons/icon-maskable-512.png")                 # maskable safe zone: 80%
    save(resized(rounded(sq), 1024), "android-app/assets/icon-only.png")
    save(padded(sq, 1024, 0.82), "android-app/assets/icon-background.png")     # adaptive icon: capacitor-assets shows this in the 72dp visible area; 82% keeps the art inside a round mask
    save(np.zeros((1024, 1024, 4), np.uint8), "android-app/assets/icon-foreground.png")

    light, dark, header = logo_layers()
    save(fit(light, 1200), "brand/paskle-logo.png")
    save(fit(dark, 1200), "brand/paskle-logo-dark.png")
    save(fit(header, 600), "brand/paskle-logo-header.png")
    save(on_canvas(light, 2732, 2732, (255, 255, 255), 1800), "android-app/assets/splash.png")
    save(on_canvas(dark, 2732, 2732, NAVY, 1800), "android-app/assets/splash-dark.png")
    fg = on_canvas(light, 1024, 500, (255, 255, 255), 820)
    save(fg, "android-app/store-assets/feature-graphic.png"); save(fg, "brand/og-image.png")

if __name__ == "__main__":
    main()
