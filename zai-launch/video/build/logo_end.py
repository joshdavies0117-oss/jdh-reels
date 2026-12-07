#!/usr/bin/env python3
"""Render the 4-second ending: "INTRODUCING", then the Zimbabwe AI Institute logo builds in.

Everything is drawn here from the supplied logo file; nothing is generated elsewhere.
Usage: python3 logo_end.py <logo.jpg> <out.mp4> [still_times...]
"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont

LOGO, OUT = sys.argv[1], sys.argv[2]
STILLS = [float(t) for t in sys.argv[3:]]
W, H, FPS, DUR = 1920, 1080, 25, 4.0
FONT = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
GOLD = np.array([201, 151, 40], np.float32)
INK = (28, 28, 30)

src = Image.open(LOGO).convert('RGB')
C = np.array([639.0, 645.0])          # centre of the logo's content in the source file
S0 = 1.02                             # display scale: content about 820 px tall
# Layers: (name, source box x0, y0, x1, y1)
LAYERS = {'emblem': (120, 230, 1160, 895), 'word': (120, 897, 1160, 1007), 'tag': (120, 1009, 1160, 1055)}
crops = {k: np.asarray(src.crop(b), np.float32) for k, b in LAYERS.items()}

def clamp(x): return max(0.0, min(1.0, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def ramp(t, a, b): return clamp((t - a) / (b - a))

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r2 = ((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2
VIGNETTE = (1 - 0.05 * r2)[..., None]

def place(canvas, name, t_scale, opacity, wipe=None, dy=0.0, glob=1.0, shine=None):
    """Multiply-composite one white-backed layer onto the white canvas."""
    if opacity <= 0: return
    x0, y0, x1, y1 = LAYERS[name]
    lc = np.array([(x0 + x1) / 2, (y0 + y1) / 2])
    k = S0 * glob * t_scale
    w, h = max(1, round((x1 - x0) * k)), max(1, round((y1 - y0) * k))
    img = np.asarray(Image.fromarray(crops[name].astype(np.uint8)).resize((w, h), Image.LANCZOS), np.float32)
    cx, cy = np.array([W / 2, H / 2]) + (lc - C) * S0 * glob + np.array([0, dy])
    px, py = round(cx - w / 2), round(cy - h / 2)
    ink = 255 - img
    a = opacity
    if wipe is not None:            # centre-out reveal, soft edge
        half = wipe * (w / 2 + 40)
        col = np.clip((half - np.abs(np.arange(w) - w / 2)) / 40, 0, 1)[None, :, None]
        a = a * col
    lay = 255 - ink * a
    if shine is not None:           # diagonal light band over the inked pixels
        gx = np.arange(w)[None, :] + 0.45 * np.arange(h)[:, None]
        pos = -300 + shine * (w + 0.45 * h + 600)
        band = np.exp(-((gx - pos) ** 2) / (2 * 55 ** 2))[..., None]
        m = np.clip(ink.min(2, keepdims=True) / 60, 0, 1) * (img.max(2, keepdims=True) > 90)
        lay = lay + (255 - lay) * 0.65 * band * m * a
    # clip to canvas
    sx0, sy0 = max(0, -px), max(0, -py)
    dx0, dy0 = max(0, px), max(0, py)
    dx1, dy1 = min(W, px + w), min(H, py + h)
    if dx1 <= dx0 or dy1 <= dy0: return
    seg = lay[sy0:sy0 + (dy1 - dy0), sx0:sx0 + (dx1 - dx0)]
    canvas[dy0:dy1, dx0:dx1] *= seg / 255

def sparkle(canvas, x, y, s, amt):
    if amt <= 0: return
    r = int(s * 3)
    x0, x1, y0, y1 = max(0, x - r), min(W, x + r), max(0, y - r), min(H, y + r)
    gy, gx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    dx, dy = gx - x, gy - y
    star = np.exp(-(dx ** 2) / (2 * 2.2 ** 2) - (dy ** 2) / (2 * s ** 2)) + \
           np.exp(-(dy ** 2) / (2 * 2.2 ** 2) - (dx ** 2) / (2 * s ** 2)) + \
           1.6 * np.exp(-(dx ** 2 + dy ** 2) / (2 * 4 ** 2))
    star = np.clip(star * amt, 0, 1)[..., None]
    canvas[y0:y1, x0:x1] = canvas[y0:y1, x0:x1] * (1 - star) + np.array([255, 250, 228]) * star

font = ImageFont.truetype(FONT, 92)
def introducing(canvas, t):
    a = ramp(t, 0.12, 0.5) * (1 - ramp(t, 1.12, 1.42))
    if a <= 0: return
    track = 16 + 22 * ease_io(t / 1.45)     # letter spacing opens out
    letters = 'INTRODUCING'
    widths = [font.getlength(ch) for ch in letters]
    total = sum(widths) + track * (len(letters) - 1)
    lift = -18 * ease_io(ramp(t, 1.1, 1.45))
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
    x = W / 2 - total / 2
    for ch, cw in zip(letters, widths):
        d.text((x, H / 2 - 58 + lift), ch, font=font, fill=255); x += cw + track
    m = np.asarray(im, np.float32)[..., None] / 255 * a
    canvas[:] = canvas * (1 - m) + np.array(INK, np.float32) * m
    # gold hairlines growing out from the word
    grow = ease_out(ramp(t, 0.3, 1.1)) * 260
    y = int(H / 2 + 2 + lift)
    for side in (-1, 1):
        xa = W / 2 + side * (total / 2 + 40)
        xb = xa + side * grow
        lo, hi = int(min(xa, xb)), int(max(xa, xb))
        if hi > lo:
            canvas[y - 1:y + 2, lo:hi] = canvas[y - 1:y + 2, lo:hi] * (1 - a) + GOLD * a

def frame(t):
    canvas = np.full((H, W, 3), 255.0, np.float32)
    introducing(canvas, t)
    glob = 1.0 + 0.025 * ease_io(ramp(t, 1.9, 4.0))           # slow push-in while it holds
    e = ease_out(ramp(t, 1.28, 2.05))
    place(canvas, 'emblem', 1.12 - 0.12 * e, ramp(t, 1.28, 1.62), glob=glob,
          shine=ramp(t, 2.3, 3.05) if 2.3 <= t <= 3.05 else None)
    place(canvas, 'word', 1.0, 1.0 if t >= 1.78 else 0.0, wipe=ease_out(ramp(t, 1.78, 2.3)), glob=glob)
    place(canvas, 'tag', 1.0, 1.0 if t >= 2.1 else 0.0, wipe=ease_out(ramp(t, 2.1, 2.7)), glob=glob)
    # sparkles: the gold ball on the i, then the top of the egg
    def at(sx, sy):
        p = np.array([W / 2, H / 2]) + (np.array([sx, sy]) - C) * S0 * glob
        return int(p[0]), int(p[1])
    s1 = np.sin(np.pi * ramp(t, 2.85, 3.45)); sparkle(canvas, *at(1093, 404), 26, s1)
    s2 = np.sin(np.pi * ramp(t, 2.45, 3.0)); sparkle(canvas, *at(668, 300), 20, s2 * 0.9)
    canvas *= VIGNETTE
    return np.clip(canvas, 0, 255).astype(np.uint8)

if STILLS:
    for t in STILLS:
        Image.fromarray(frame(t)).save(OUT.replace('.mp4', f'_{t:.2f}.jpg'), quality=90)
    sys.exit(0)

p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                      '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '14',
                      '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
for n in range(int(DUR * FPS)):
    p.stdin.write(frame(n / FPS).tobytes())
p.stdin.close(); sys.exit(p.wait())
