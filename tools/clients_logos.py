"""Turn the client logos in ../io2 portfolio/logos into clean, transparent WebP marks: single-colour white by default, or original colours with LOGO_COLOUR_OUT=assets/clients (what the site uses).
Background is removed by colour keying (or gold keying / existing alpha), then the mark is upscaled with
smoothed edges so small source files stay sharp on retina screens. Output: assets/clients/<slug>.webp
Usage: python3 tools/clients_logos.py   (needs Pillow + numpy)"""
import os, numpy as np
from PIL import Image, ImageFilter
SRC = os.path.join(os.path.dirname(__file__), '..', '..', 'io2 portfolio', 'logos')
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'clients')
BOX = (560, 200)  # 2x the largest display size

# slug, file, mode, crop
LOGOS = [
    ("venice", "14.webp", "alpha", None),
    ("bayan", "775b08_b868477ffb6f46cda08016d03bb980c8~mv2.jpg", "key", None),
    ("sip", "Black-And-White-Illustrative-Furniture-Logo-1-3.webp", "alpha", None),
    ("comex", "images (1).jpeg", "key-soft", (225, 90, 765, 280)),  # larger file; "32nd edition" cropped off
    ("doctor-station", "IMG_8096.PNG", "key", (0, 790, 1284, 1640)),
    ("al-majd-cars", "IMG_8097.PNG", "gold", (100, 840, 1185, 1925)),
    ("alsaada-group", "Logo 2.png", "alpha+black", None),
    ("cc", "channels4_profile.jpg", "key", (120, 200, 780, 700)),
    ("ministry-of-commerce", "images (1) copy.jpeg", "key", None),
    ("sama-real-estate", "images (1).png", "key", None),
    ("liquid-sky", "images (2) copy.jpeg", "key", None),
    ("lu2lu2", "images (2).jpeg", "key", None),
    ("al-hajis", "images (3).jpeg", "key", None),
    ("gpo", "images (4).jpeg", "key", None),
    ("qsd", "images copy.jpeg", "key", None),
    ("muscat-university", "images copy.png", "key", None),
    ("seapearls", "images.jpeg", "key", None),
    ("icem", "images.png", "key", None),
    ("kely", "logo (1).png", "alpha", None),
    ("spine-line", "logo-spine-line.png", "alpha", None),
    ("plamore", "logo.png", "alpha", None),
    ("talabat", "talabat-oman-430x430.webp", "white", (60, 172, 359, 252)),  # wordmark only (the flag badge sits right of x=360); white letters on orange
    ("pepsico", "pepsico.webp", "alpha", None),
    ("splash", "splash.jpg", "key", None),
    ("careem", "careem.webp", "alpha", None),
    ("vodafone", "vodafone.webp", "alpha", None),
    ("booking", "booking.png", "alpha", None),
    ("number1", "number1-mohamed-ramadan.png", "key", None),
    ("wadi-degla", "wadi-degla.png", "gold", None),  # keep the yellow, drop the black so the crest keeps its detail
    ("crystolight", "crystolight.png", "key", None),
]

def smooth(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)

def mask(im, mode):
    rgba = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb, a0 = rgba[..., :3], rgba[..., 3] / 255
    if mode == 'alpha':
        return a0
    if mode == 'alpha+black':
        return a0 * smooth(np.linalg.norm(rgb, axis=2), 60, 140)
    if mode == 'gold':
        mx, mn = rgb.max(2), rgb.min(2)
        sat = (mx - mn) / np.maximum(mx, 1)
        return a0 * smooth(sat * mx / 255, .14, .32)
    if mode == 'white':  # white mark on a coloured or shadowed background: key on the darkest channel
        return smooth(rgb.min(2), 70, 190)
    border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    bg = np.median(border, axis=0)
    lo, hi = {'key-soft': (10, 45), 'key-hard': (110, 200)}.get(mode, (22, 95))  # soft: light gradients inside the mark; hard: drop shadows near the mark
    return smooth(np.linalg.norm(rgb - bg, axis=2), lo, hi)

def colour(im, a, mode):
    """Original colours under the mask: remove the background colour mixed into edge pixels (un-blend)."""
    rgba = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb = rgba[..., :3]
    if mode.startswith('alpha'):
        return rgb
    border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    bg = np.median(border, axis=0)
    k = np.maximum(a, .08)[..., None]
    return np.clip((rgb - (1 - k) * bg) / k, 0, 255)


def adapt(rgb, on_dark):
    """Neutral (black/grey/white) parts flip so they stay readable on the site background; brand colours stay."""
    mx, mn = rgb.max(2), rgb.min(2)
    sat = (mx - mn) / np.maximum(mx, 1)
    lum = (rgb @ np.array([.2126, .7152, .0722])) / 255
    neutral = smooth(.28 - sat, 0, .12)  # 1 = grey, 0 = coloured
    flip = neutral * (smooth(.5 - lum, 0, .15) if on_dark else smooth(lum - .62, 0, .15))
    return rgb * (1 - flip[..., None]) + (255 - rgb) * flip[..., None]


def save(rgb, a, path):
    w, h = a.size
    s = min(BOX[0] / w, BOX[1] / h)
    size = (max(1, round(w * s)), max(1, round(h * s)))
    im = Image.fromarray(np.dstack([rgb, np.asarray(a, np.float32)]).astype(np.uint8))
    im = im.convert('RGBa').resize(size, Image.LANCZOS).convert('RGBA')  # premultiplied: no dark fringes
    al = im.getchannel('A')
    if s > 1.3:
        al = al.filter(ImageFilter.GaussianBlur(min(2.5, s * .3))).point(lambda v: int(max(0, min(255, (v - 128) * 1.9 + 128))))
    im.putalpha(al)
    im.save(path, 'WEBP', lossless=True, quality=100, method=6)
    if os.path.getsize(path) > 79_000:  # keep logos under 80 KB: lossy colour, exact transparency
        im.save(path, 'WEBP', quality=95, alpha_quality=100, method=6)
    return s


# contrast boost for logos whose own colours are faint on one of the backgrounds: slug -> (on dark, on light)
BOOST = {"doctor-station": (.55, 0), "icem": (.5, 0), "gpo": (.5, 0), "booking": (.45, 0), "wadi-degla": (0, .45), "seapearls": (0, .4)}


def boost(rgb, k, on_dark):
    """Dark parts get lighter on the dark site / light parts get darker in light mode; hue is kept."""
    if not k: return rgb
    lum = ((rgb @ np.array([.2126, .7152, .0722])) / 255)[..., None]
    return rgb + (255 - rgb) * k * (1 - lum) if on_dark else rgb * (1 - k * lum)


if __name__ == '__main__':  # helpers above are also used by tools/design_images.py
    COLOUR = os.environ.get('LOGO_COLOUR_OUT')  # set to a folder to write the colour versions (<slug>.webp for dark, <slug>-lt.webp for light mode)
    if COLOUR:
        os.makedirs(COLOUR, exist_ok=True)
        for slug, f, mode, crop in LOGOS:
            im = Image.open(os.path.join(SRC, f))
            if crop: im = im.crop(crop)
            m = mask(im, mode)
            if mode == 'key-soft': m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(3)), np.float32) / 255
            rgb = colour(im, m, mode)
            a = Image.fromarray((m * 255).astype(np.uint8))
            bb = a.point(lambda v: 255 if v > 24 else 0).getbbox()
            a = a.crop(bb); x0, y0, x1, y1 = bb
            for suffix, dark in (('', True), ('-lt', False)):
                save(boost(adapt(rgb[y0:y1, x0:x1], dark), BOOST.get(slug, (0, 0))[0 if dark else 1], dark), a, os.path.join(COLOUR, slug + suffix + '.webp'))
            print('colour', slug)
        raise SystemExit

    os.makedirs(OUT, exist_ok=True)
    for slug, f, mode, crop in LOGOS:
        im = Image.open(os.path.join(SRC, f))
        if crop: im = im.crop(crop)
        a = Image.fromarray((mask(im, mode) * 255).astype(np.uint8))
        if mode == 'key-soft': a = a.filter(ImageFilter.MedianFilter(3))  # JPEG speckle
        bb = a.point(lambda v: 255 if v > 24 else 0).getbbox()
        a = a.crop(bb)
        w, h = a.size
        s = min(BOX[0] / w, BOX[1] / h)
        a = a.resize((max(1, round(w * s)), max(1, round(h * s))), Image.LANCZOS)
        if s > 1.3:  # upscaled: soften the stair-steps, then re-sharpen the edge
            a = a.filter(ImageFilter.GaussianBlur(min(2.5, s * .3)))
            a = a.point(lambda v: int(max(0, min(255, (v - 128) * 1.9 + 128))))
        out = Image.new('RGBA', a.size, (255, 255, 255, 0))
        out.putalpha(a)
        out = Image.composite(Image.new('RGBA', a.size, (255, 255, 255, 255)), out, a)
        out.save(os.path.join(OUT, slug + '.webp'), 'WEBP', lossless=True, quality=100, method=6)
        print(f'{slug:22s} {mode:12s} src {w}x{h} -> {a.size[0]}x{a.size[1]} (x{s:.1f})')
