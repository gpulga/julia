"""Blog cover generator. Usage (needs pillow, numpy, scipy):
    python3 scripts/blog/illustrate.py <photo> site/img/blog/<slug>.webp <seed> [ink threshold, default -0.004; lower = fewer lines]

Also writes a JPEG copy to site/img/blog/og/ for share previews.

Turns a photo into a hand-drawn editorial illustration in the site palette: the whole photo is
fitted to the height of a 1200x800 sheet, drawn with plum ink outlines (XDoG) with wobble,
hatching in the shadows and lavender/lilac washes, and fades into the paper toward the edges
(a vignette with an irregular, painted border), so every cover shares one layout."""
import os
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

W, H = 1200, 800
hexc = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float) / 255
PAPER = hexc("#FBF9FC")
WASH = [hexc("#E9DDEE"), hexc("#D3BEDC")]
INK = hexc("#3C2041")


def smooth(x, s):
    return ndi.gaussian_filter(x, s)


def noise(rng, s, amp=1.0):
    n = smooth(rng.standard_normal((H, W)), s)
    return n / (n.std() + 1e-9) * amp


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def draw(src, dst, seed, ink_eps=-0.004):
    rng = np.random.default_rng(seed)
    im = Image.open(src).convert("RGB")
    w, h = im.size
    pw = min(W, round(w * H / h))
    ph = min(H, round(h * pw / w))
    im = im.resize((pw, ph), Image.LANCZOS)
    a = np.asarray(im, float) / 255
    Lp = a @ [0.299, 0.587, 0.114]
    lo, hi = np.percentile(Lp, [2, 98])
    Lp = np.clip((Lp - lo) / (hi - lo), 0, 1)
    x0, y0 = (W - pw) // 2, (H - ph) // 2
    L = np.ones((H, W))
    L[y0:y0 + ph, x0:x0 + pw] = Lp
    # edge-padded copy for filtering, so the photo border does not draw a line
    Lf = np.pad(Lp, ((y0, H - ph - y0), (x0, W - pw - x0)), mode="edge")
    # vignette: drawing fades into the paper toward the photo's sides, with a painted edge
    yy0, xx0 = np.mgrid[0:H, 0:W].astype(float)
    rx, ry = pw / 2 * 0.98, H / 2 * 1.35
    r = ((np.abs(xx0 - W / 2) / rx) ** 4 + (np.abs(yy0 - H / 2) / ry) ** 4) ** 0.25
    r += noise(rng, 22, 0.035) + noise(rng, 6, 0.012)
    vig = smoothstep(0.98, 0.7, r)

    # watercolor washes: soft tone, posterized with painted, noisy thresholds
    base = smooth(ndi.median_filter(Lf, 13), 5)
    t = base + noise(rng, 40, 0.025) + noise(rng, 9, 0.006)
    t = 1 - (1 - t) * vig
    levels = [0.56, 0.3]
    col = np.broadcast_to(PAPER, (H, W, 3)).copy()
    edge = np.zeros((H, W))
    for thr, c in zip(levels, WASH):
        m = smoothstep(thr + 0.03, thr - 0.03, t)
        m = smooth(m, 1.6)
        edge += np.clip(np.abs(np.gradient(m)[0]) + np.abs(np.gradient(m)[1]), 0, 1)
        col = col * (1 - m[..., None]) + c * m[..., None]
    wet = 1 - np.all(np.isclose(col, PAPER, atol=0.01), axis=-1)
    col *= (1 - 0.02 * noise(rng, 1.6) * wet)[..., None]
    col *= (1 - 0.35 * np.clip(edge, 0, 0.3))[..., None]  # pigment pooling at wash edges

    # cross-hatching in the shadows
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    def hatch(angle, period, wob_seed):
        r = np.random.default_rng(wob_seed)
        wob = smooth(r.standard_normal((H, W)), 18); wob = wob / wob.std() * 1.6
        u = (xx * np.cos(angle) + yy * np.sin(angle) + wob) / period
        d = np.abs(u - np.round(u)) * period
        g = smooth(r.standard_normal((H, W)), 4); gaps = g > -0.5 * g.std()
        return np.clip(1.0 - d, 0, 1) * gaps
    ts = base
    h1 = hatch(np.pi / 3.2, 6.0, seed + 1) * smoothstep(0.26, 0.14, ts)
    h2 = hatch(-np.pi / 4, 6.5, seed + 2) * smoothstep(0.1, 0.03, ts)
    hat = np.clip(h1 + h2, 0, 1) * 0.5 * smoothstep(0.85, 0.6, r)

    # ink outlines: XDoG on the lightly smoothed image, wobbled and cleaned of specks
    Ls = smooth(ndi.median_filter(Lf, 5), 0.8)
    D = smooth(Ls, 1.8) - 0.985 * smooth(Ls, 2.9)
    ink = np.clip(-np.tanh(160 * (D - ink_eps)), 0, 1)
    lab, n = ndi.label(ink > 0.35)
    if n:
        sizes = ndi.sum(np.ones_like(ink), lab, range(1, n + 1))
        keep = np.zeros(n + 1, bool); keep[1:] = sizes >= 90
        ink *= ndi.binary_dilation(keep[lab], iterations=1)
    dx, dy = noise(rng, 10, 1.1), noise(rng, 10, 1.1)
    ink = ndi.map_coordinates(ink, [yy + dy, xx + dx], order=1, mode="nearest")
    ink *= (0.72 + 0.28 * smoothstep(-1, 1, noise(rng, 14))) * smoothstep(0.96, 0.78, r)

    out = col * (1 - hat[..., None]) + INK * hat[..., None]
    out = out * (1 - ink[..., None]) + INK * ink[..., None]
    fib = smooth(rng.standard_normal((H, W)), (0.6, 5)); fib /= fib.std()
    out *= (1 - 0.008 * fib)[..., None]
    pic = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))
    pic.save(dst, quality=80, method=6)
    og_dir = os.path.join(os.path.dirname(dst), "og")
    os.makedirs(og_dir, exist_ok=True)
    pic.save(os.path.join(og_dir, os.path.splitext(os.path.basename(dst))[0] + ".jpg"), quality=82)


if __name__ == "__main__":
    draw(sys.argv[1], sys.argv[2], int(sys.argv[3]), *(float(x) for x in sys.argv[4:]))
