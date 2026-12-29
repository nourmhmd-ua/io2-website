"""Keep photos under 100 KB. save_webp() picks the widest step that still looks good inside the limit:
full width, then 1200, 1080 and 960 px, at quality 60 to 80. A very detailed photo that needs less than quality 60 at 960 px
is saved at 960 px with the best quality that fits.
Used by design_images.py (gallery slides and covers) and work_videos.sh (posters).
Shrink existing files that are over the limit, in place:  python3 tools/image_budget.py <file.webp> ..."""
import io, os, sys
from PIL import Image

LIMIT = 99_000  # bytes
STEPS = (1200, 1080, 960)
GOOD, BEST = 60, 80


def best_fit(im, lo, hi):
    """(quality, bytes) of the highest WebP quality in lo..hi that stays under LIMIT, or None."""
    found = None
    while lo <= hi:
        q = (lo + hi) // 2
        b = io.BytesIO()
        im.save(b, 'WEBP', quality=q, method=6)
        if b.tell() < LIMIT:
            found, lo = (q, b.getvalue()), q + 1
        else:
            hi = q - 1
    return found


def save_webp(im, path, best=BEST):
    im = im.convert('RGB')
    for w in (im.width, *(s for s in STEPS if s < im.width)):
        step = im if w == im.width else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        fit = best_fit(step, GOOD, best)
        if fit:
            break
    else:
        fit = best_fit(step, 20, GOOD - 1)
        assert fit, f'{path}: does not fit in {LIMIT} bytes'
    with open(path, 'wb') as f:
        f.write(fit[1])
    return step.size, fit[0], len(fit[1])


if __name__ == '__main__':
    for p in sys.argv[1:]:
        old = os.path.getsize(p)
        if old < LIMIT:
            continue
        with Image.open(p) as im:
            im.load()
        size, q, new = save_webp(im, p)
        print(f'{p}: {old // 1000} KB -> {new // 1000} KB ({size[0]}x{size[1]}, quality {q})')
