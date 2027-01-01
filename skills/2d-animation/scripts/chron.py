"""chron.py: the chronicle style. Shaded drawings that snap from pose to pose, under a camera that never quite stops.
Run with TOON_SIZE=1920x960x30. Times are in frames at 30 fps. See references/chronicle.md."""
from functools import lru_cache
import cv2
import numpy as np
import toon as t

SQUASH_BIG, SQUASH_SMALL = .83, .94                 # how low the figure goes before the new drawing


@lru_cache(maxsize=60)
def load(path, key=None):
    """A drawing with its soft shading kept (toon.load makes flat colours)."""
    return t.load(path, key=key, snap=False)


def swap(f, at, amount=SQUASH_BIG):
    """(new drawing yet?, height) around a pose change. Down 2 frames, new drawing on the 3rd, full height on the 6th."""
    i = f - at
    keys = {0: 1 - (1 - amount) * .55, 1: amount, 2: amount + (1 - amount) * .1, 3: amount + (1 - amount) * .5,
            4: amount + (1 - amount) * .88, 5: 1 + (1 - amount) * .08, 6: 1 + (1 - amount) * .03}
    return i >= 2, keys.get(i, 1.0)


def enter(f, at):
    """Height of a figure or prop that pops up: starts flat, full in 4 frames, a little over, still. 0 = not there yet."""
    i = f - at
    return 0.0 if i < 0 else {0: .45, 1: .72, 2: .93, 3: 1.05, 4: 1.02}.get(i, 1.0)


def stand(im, height, foot, size=1.0, x=0, y=0):
    """Squash round the feet. It gets a little wider as it gets lower."""
    return t.affine(im, x, y, sx=size * (1 + (1 - height) * .45), sy=size * height, at=foot)


def poses(f, plan, foot, **k):
    """plan = [(0, drawing), (40, drawing), ...]: the right drawing at the right height for frame f."""
    now = 0
    for n, (at, _) in enumerate(plan[1:], 1):
        if swap(f, at)[0]:
            now = n
    height = next((swap(f, at)[1] for at, _ in plan[1:] if 0 <= f - at <= 6), 1.0)
    return stand(plan[now][1], height, foot, **k)


def drift(im, f, rate=.01, at=None, start=1.0):
    """Slow zoom, 1 % a second. A minus rate pulls out: then start at 1.06 or more."""
    x, y = at or (t.W / 2, t.H / 2)
    return t.camera(im, x, y, max(1.0, start + rate * f / t.FPS)) if not at else _toward(im, x, y, max(1.0, start + rate * f / t.FPS))


def punch(f, at, big=1.5, frames=7):
    """Zoom for the punch word: fast, then soft."""
    return 1 + (big - 1) * float(t.eout((f - at) / frames))


def _toward(im, x, y, z):
    """Zoom on a point and never show the edge of the picture."""
    hw, hh = t.W / (2 * z), t.H / (2 * z)
    k = 1 - 1 / z if z > 1 else 0
    cx, cy = t.W / 2 + (x - t.W / 2) * min(1, k * 3), t.H / 2 + (y - t.H / 2) * min(1, k * 3)
    return t.camera(im, float(np.clip(cx, hw, t.W - hw)), float(np.clip(cy, hh, t.H - hh)), z)


zoom = _toward


def soft(im, blur=2.5):
    """A set behind the figures: slightly out of focus, so the ink in front stands out."""
    return cv2.GaussianBlur(im, (0, 0), blur)


def light(im, lit="#FFFFFF", dark="#9A97BC", side=-1):
    """Fit a figure drawn in neutral light into a set. side = -1: the light comes from the left."""
    a = im[..., 3]
    xs = np.where(a.max(0) > .5)[0]
    if not len(xs):
        return im
    x0, x1 = xs[0], xs[-1] + 1
    k = np.clip((np.arange(t.W) - x0) / (x1 - x0), 0, 1)
    k = t.ease((k if side < 0 else 1 - k) * 1.3 - .25)[None, :, None]
    white = np.clip((im[..., :3].min(-1, keepdims=True) / np.maximum(a[..., None], .01) - .8) / .12, 0, 1)
    k = k * (1 - white)                                         # the white of a face stays flat: a fade on it looks airbrushed
    tone = (t.hexc(lit) * (1 - k) + t.hexc(dark) * k) / 255
    return np.dstack([im[..., :3] * tone, a]).astype(np.float32)


def lamp_light(im, x, y, r, tone=(1.0, .91, .72)):
    """Warm light of a lamp on the figure that holds it: one hard-edged pool round (x, y)."""
    yy, xx = np.mgrid[:t.H, :t.W]
    m = np.clip((r - np.hypot(xx - x, yy - y)) / 3 + .5, 0, 1)[..., None]
    rgb = im[..., :3] * (1 - m) + im[..., :3] * np.float32(tone) * m
    return np.dstack([rgb, im[..., 3]]).astype(np.float32)


def ground(im, x, y, rx, k=.5, lean=0.0):
    """Shadow on the floor: a dark patch under the feet and, with `lean`, a long hard shape away from the light (+1 = to the right).
    It keeps the colour of the floor. Put it on the set before the figure."""
    m, far = np.zeros((t.H, t.W), np.uint8), np.zeros((t.H, t.W), np.uint8)
    cv2.ellipse(m, (int(x), int(y)), (int(rx * (.55 if lean else 1)), int(rx * .1)), 0, 0, 360, 255, -1, cv2.LINE_AA)
    if lean:
        u = np.float32([(-.5, 0), (-.3, .07), (.45, .06), (1.2, -.05), (1.75, -.17), (2.0, -.25), (1.75, -.28), (1.2, -.2), (.3, -.07), (-.3, -.05)])
        cv2.fillPoly(far, [np.int32(u * (rx * lean, rx) + (x, y))], 255, cv2.LINE_AA)
    shade = np.maximum(m * (k * 1.25), far * k)[..., None].astype(np.float32) / 255
    tint = np.float32([1, .9, .72])                             # blue goes last: shadows on a floor are never grey
    return np.dstack([im[..., :3] * (1 - np.minimum(shade, .85) * tint), im[..., 3]]).astype(np.float32)


def finish(im, glow=.18, corners=.3):
    """Bloom on the brightest places and darker corners. Always last. No grain: the style is clean."""
    c = im[..., :3]
    hot = cv2.GaussianBlur(np.clip(c - .82, 0, 1) * 4, (0, 0), 22)
    c = 1 - (1 - c) * (1 - glow * hot.clip(0, 1))
    y, x = np.mgrid[-1:1:t.H * 1j, -1:1:t.W * 1j]
    return np.dstack([c * (1 - corners * np.clip(np.hypot(x, y) - .6, 0, 1) ** 1.5)[..., None], im[..., 3]]).clip(0, 1).astype(np.float32)


WHITE = 1.045
INK = "#1B0F0B"                                     # very dark brown: pure black looks like a sticker


@lru_cache(maxsize=24)
def _cut(path, key):
    """The whole drawing without its flat background, at its own size, and the box (x0, y0, x1, y1) of the figure."""
    raw = cv2.imread(str(t.R / path))
    if raw is None:
        raise FileNotFoundError(f"cannot read the drawing {t.R / path}")
    im = np.dstack([cv2.cvtColor(raw, cv2.COLOR_BGR2RGB), np.full(raw.shape[:2], 255, np.uint8)]).astype(np.float32)
    whole = im[..., :3].copy()
    a, im = t._unkey(im, t.hexc(key))
    a = np.clip((a - .22) / .78, 0, 1)                          # a lamp tints the green next to it: weak key goes too
    # Dark green cloth is not background: only clear key areas and 4 px round them may be see-through.
    clear = cv2.morphologyEx((a[..., 0] < .15).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    near, edge = (cv2.dilate(clear, np.ones((n, n), np.uint8))[..., None] > 0 for n in (9, 25))
    ch = int(np.argmax(t.hexc(key)))
    other = np.delete(whole, ch, 2).max(-1)
    clean = whole.copy()
    clean[..., ch] = np.where(edge[..., 0], np.minimum(whole[..., ch], other), whole[..., ch])      # no key colour in the ink
    a = np.where(near, a, 1).astype(np.float32)
    im = np.dstack([np.where(near, im[..., :3], clean), im[..., 3:]])
    rest = np.delete(im[..., :3], ch, 2).max(-1)                # green specks between two strokes of ink, anywhere in the drawing
    im[..., ch] = np.where(im[..., ch] - rest > .4 * im[..., ch], rest, im[..., ch])
    n, lab, stat, _ = cv2.connectedComponentsWithStats((a[..., 0] > .5).astype(np.uint8))
    if n < 2:
        raise ValueError(f"no figure found on the flat background of {path}")
    big = max(range(1, n), key=lambda i: stat[i, 4])            # motion lines and specks around the figure go away
    keep = cv2.dilate((lab == big).astype(np.uint8), np.ones((7, 7), np.uint8))[..., None]
    x, y, w, h = stat[big, :4]
    a = a * keep
    return np.dstack([im[..., :3] * a / 255, a]).astype(np.float32), (x, y, x + w, y + h)


@lru_cache(maxsize=40)
def figure(path, height, x, y, ink=5, flip=False, like=None, key="#00FF00", trim=0):
    """A figure on flat green, any picture format, put into the frame: `height` px tall, feet at (x, y).
    ink = px added outside the outline (image tools draw it too thin). like = the first pose of this shot: same size and same floor spot.
    trim = px taken off the edge first: the last trace of the background colour goes, the added ink covers the gap."""
    im, box = _cut(path, key)
    im = np.dstack([np.minimum(im[..., :3] * WHITE, im[..., 3:]), im[..., 3:]])      # paper white becomes pure white
    x0, y0, x1, y1 = _cut(like, key)[1] if like else box
    s = height / (y1 - y0)
    m = np.float32([[s, 0, x - s * (x0 + x1) / 2], [0, s, y - s * y1]])
    if flip:
        m = np.float32([[-1, 0, 2 * x], [0, 1, 0]]) @ np.vstack([m, [0, 0, 1]])
    if s < .7:                                                  # clean small lines: blur before shrinking
        im = cv2.GaussianBlur(im, (0, 0), .35 / s)
    out = cv2.warpAffine(im, m.astype(np.float32), (t.W, t.H), flags=cv2.INTER_LINEAR).clip(0, 1)
    if trim:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * trim + 1, 2 * trim + 1))
        core = cv2.GaussianBlur(cv2.erode(out[..., 3], k), (0, 0), .7)
        out = out * np.minimum(1, core / np.maximum(out[..., 3], 1e-4))[..., None]
    if ink:
        brush = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * ink + 1, 2 * ink + 1))
        rim = cv2.GaussianBlur(cv2.dilate(out[..., 3], brush), (0, 0), .8)[..., None]
        under = np.dstack([rim * t.hexc(INK) / 255, rim])
        out = t.over(under, out)
    return out.astype(np.float32)
