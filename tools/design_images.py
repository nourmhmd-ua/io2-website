"""Make the Design section images from ../io2 portfolio/design/<slug>/NN.jpg:
  assets/design/<slug>/cover.webp  900x506 centre crop (16:9) of the first listed image
  assets/design/<slug>/NN.webp     gallery images, max 1400px wide, numbered in display order
  assets/design/logos/<slug>.webp  white mark on transparent background (same treatment as the clients strip)
Usage: python3 tools/design_images.py   (needs Pillow + numpy)"""
import os, sys, numpy as np
from PIL import Image, ImageOps
sys.path.insert(0, os.path.dirname(__file__))
from design_data import DESIGN, LOGOS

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
    rgb = np.asarray(im.crop((im.width // 16, im.height // 16, im.width * 15 // 16, im.height * 15 // 16))).astype(np.float32)  # skip slide edges
    border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    a = Image.fromarray((smooth(np.linalg.norm(rgb - np.median(border, axis=0), axis=2), 22, 95) * 255).astype(np.uint8))
    a = a.crop(a.point(lambda v: 255 if v > 24 else 0).getbbox())
    s = min(BOX[0] / a.width, BOX[1] / a.height, 1)
    a = a.resize((max(1, round(a.width * s)), max(1, round(a.height * s))), Image.LANCZOS)
    out = Image.new('RGBA', a.size, (255, 255, 255, 0))
    out.putalpha(a)
    out.save(os.path.join(OUT, 'logos', slug + '.webp'), quality=90, method=6)
print('design images done')
