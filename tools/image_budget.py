"""Keep photos under 100 KB. save_webp() picks the widest step that still looks good inside the limit:
full width, then 1200, 1080 and 960 px, at quality 60 to 80. A very detailed photo that needs less than quality 60 at 960 px
is saved at 960 px with the best quality that fits; below quality 40 it goes to 840 or 720 px instead.
Used by design_images.py (gallery slides and covers, with the lower PHOTO_LIMIT) and work_videos.sh (posters).
save_steps() also writes the smaller copies that srcset offers to phones: <name>-480.webp and <name>-720.webp.
Shrink existing files that are over the limit, in place:  python3 tools/image_budget.py <file.webp> ..."""
import io, os, sys
from PIL import Image

LIMIT = 99_000  # bytes
PHOTO_LIMIT = 79_000  # design gallery: every file under 80 KB
STEPS = (1200, 1080, 960)
TIGHT = (840, 720)  # only when 960 px would need less than quality FAIR
FAIR, GOOD, BEST = 40, 60, 80


def best_fit(im, lo, hi, limit=LIMIT):
    """(quality, bytes) of the highest WebP quality in lo..hi that stays under limit, or None."""
    found = None
    while lo <= hi:
        q = (lo + hi) // 2
        b = io.BytesIO()
        im.save(b, 'WEBP', quality=q, method=6)
        if b.tell() < limit:
            found, lo = (q, b.getvalue()), q + 1
        else:
            hi = q - 1
    return found


def save_webp(im, path, best=BEST, limit=LIMIT):
    im = im.convert('RGB')
    for w in (im.width, *(s for s in STEPS if s < im.width)):
        step = im if w == im.width else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        fit = best_fit(step, GOOD, best, limit)
        if fit:
            break
    else:
        for w in (step.width, *(s for s in TIGHT if s < step.width)):
            step = step if w == step.width else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            fit = best_fit(step, FAIR, GOOD - 1, limit)
            if fit:
                break
        else:
            fit = best_fit(step, 20, FAIR - 1, limit)
        assert fit, f'{path}: does not fit in {limit} bytes'
    with open(path, 'wb') as f:
        f.write(fit[1])
    return step.size, fit[0], len(fit[1])


def save_steps(im, path, widths=(480, 720), best=BEST, limit=PHOTO_LIMIT):
    """save_webp() plus one smaller copy per width below the final one, named <path without .webp>-<width>.webp."""
    done = save_webp(im, path, best, limit)
    for w in (w for w in widths if w < done[0][0]):
        small = im.convert('RGB').resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        save_webp(small, f'{path[:-5]}-{w}.webp', best, limit)
    return done


if __name__ == '__main__':
    for p in sys.argv[1:]:
        old = os.path.getsize(p)
        if old < LIMIT:
            continue
        with Image.open(p) as im:
            im.load()
        size, q, new = save_webp(im, p)
        print(f'{p}: {old // 1000} KB -> {new // 1000} KB ({size[0]}x{size[1]}, quality {q})')
