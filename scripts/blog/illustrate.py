"""Blog cover generator. Usage (needs pillow, numpy, scipy):
    python3 scripts/blog/illustrate.py <photo> site/img/blog/<slug>.webp <vertical focus 0-1> <seed> [ink threshold, default -0.004; lower = fewer lines]

Also writes a JPEG copy to site/img/blog/og/ for share previews.

Turns a photo into a hand-drawn editorial illustration in the site palette:
plum ink outlines (XDoG) with wobble, cross-hatching in the shadows, lavender/lilac
watercolor washes with painted (noisy) edges and granulation, on lightly textured paper."""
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


def draw(src, dst, fy, seed, ink_eps=-0.004):
    rng = np.random.default_rng(seed)
    im = Image.open(src).convert("RGB")
    w, h = im.size
    if w / h > W / H:
        cw = round(h * W / H); x0 = (w - cw) // 2; im = im.crop((x0, 0, x0 + cw, h))
    else:
        ch = round(w * H / W); y0 = round((h - ch) * fy); im = im.crop((0, y0, w, y0 + ch))
    im = im.resize((W, H), Image.LANCZOS)
    a = np.asarray(im, float) / 255
    L = a @ [0.299, 0.587, 0.114]
    lo, hi = np.percentile(L, [2, 98])
    L = np.clip((L - lo) / (hi - lo), 0, 1)

    # watercolor washes: soft tone, posterized with painted, noisy thresholds
    base = smooth(ndi.median_filter(L, 9), 4)
    t = base + noise(rng, 40, 0.03) + noise(rng, 9, 0.008)
    levels = [0.6, 0.33]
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
    hat = np.clip(h1 + h2, 0, 1) * 0.5

    # ink outlines: XDoG on the lightly smoothed image, wobbled and cleaned of specks
    Ls = smooth(ndi.median_filter(L, 5), 0.8)
    D = smooth(Ls, 1.8) - 0.985 * smooth(Ls, 2.9)
    ink = np.clip(-np.tanh(160 * (D - ink_eps)), 0, 1)
    lab, n = ndi.label(ink > 0.35)
    if n:
        sizes = ndi.sum(np.ones_like(ink), lab, range(1, n + 1))
        keep = np.zeros(n + 1, bool); keep[1:] = sizes >= 90
        ink *= ndi.binary_dilation(keep[lab], iterations=1)
    dx, dy = noise(rng, 10, 1.1), noise(rng, 10, 1.1)
    ink = ndi.map_coordinates(ink, [yy + dy, xx + dx], order=1, mode="nearest")
    ink *= 0.72 + 0.28 * smoothstep(-1, 1, noise(rng, 14))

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
    draw(sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), *(float(x) for x in sys.argv[5:]))
