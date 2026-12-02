"""Make the Design section images from ../io2 portfolio/design/<slug>/NN.jpg:
  assets/design/<slug>/cover.webp  900x506 centre crop (16:9) of the first listed image
  assets/design/<slug>/NN.webp     gallery images, max 1400px wide, numbered in display order
  assets/design/logos/<slug>.webp  original colours on transparent background, plus <slug>-lt.webp for light mode
                                   (same treatment as the clients strip, helpers from clients_logos.py)
Usage: python3 tools/design_images.py   (needs Pillow + numpy)"""
import os, sys, numpy as np
from PIL import Image, ImageOps
sys.path.insert(0, os.path.dirname(__file__))
from design_data import DESIGN, LOGOS
from clients_logos import mask, colour, adapt, save, boost
BOOST = {"colanium": .6, "svf-league": .6}  # dark green marks: lighten on the dark site

SRC = os.path.join(os.path.dirname(__file__), '..', '..', 'io2 portfolio', 'design')
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'design')
BOX = (560, 200)  # 2x the largest display size, as in clients_logos.py


def src(slug, n):
    return Image.open(os.path.join(SRC, slug, f'{n:02d}.jpg')).convert('RGB')


def smooth(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


for slug, _, _, _, imgs in DESIGN:
    os.makedirs(os.path.join(OUT, slug), exist_ok=True)
    ImageOps.fit(src(slug, imgs[0]), (900, 506), Image.LANCZOS).save(os.path.join(OUT, slug, 'cover.webp'), quality=78, method=6)
    for k, n in enumerate(imgs, 1):
        im = src(slug, n)
        im.thumbnail((1400, 1400 * 3), Image.LANCZOS)
        im.save(os.path.join(OUT, slug, f'{k:02d}.webp'), quality=80, method=6)

os.makedirs(os.path.join(OUT, 'logos'), exist_ok=True)
for slug, _, project, n in LOGOS:
    im = src(project, n)
    im = im.crop((im.width // 16, im.height // 16, im.width * 15 // 16, im.height * 15 // 16))  # skip slide edges
    m = mask(im, 'key')
    rgb = colour(im, m, 'key')
    a = Image.fromarray((m * 255).astype(np.uint8))
    x0, y0, x1, y1 = a.point(lambda v: 255 if v > 24 else 0).getbbox()
    a = a.crop((x0, y0, x1, y1))
    for suffix, dark in (('', True), ('-lt', False)):
        save(boost(adapt(rgb[y0:y1, x0:x1], dark), BOOST.get(slug, 0) if dark else 0, dark), a, os.path.join(OUT, 'logos', slug + suffix + '.webp'))
print('design images done')
