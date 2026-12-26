"""Cache-busting for images: stamp ?v=<content hash> on every image under assets/ that a built page or the built CSS uses.
Cloudflare and browsers keep images for 31 days, so a file replaced under the same name must get a new URL.
The hash (first 8 characters of the file's MD5) changes only when the file itself changes. Old stamps are replaced, so re-running is safe.
Covers src, srcset, poster, data-* attributes, preloads, structured data and CSS url(). Left alone: site icons (search engines
want a stable favicon URL), /og-image.png and videos.
Stops the build when a page points to an image that does not exist. Run after all pages are built and before sitemap.py (build.sh does this)."""
import functools, glob, hashlib, os, re

os.chdir(os.path.join(os.path.dirname(__file__), '..'))
IMAGE = re.compile(r'<link rel="(?:icon|apple-touch-icon)"[^>]*>|(assets/[\w./-]+\.(?:webp|png|jpe?g|svg))(?:\?v=\w+)?')
CSS_IMAGE = re.compile(r'(?<=url\()(["\']?)\.\./([\w./-]+\.(?:webp|png|jpe?g|svg))(?:\?v=\w+)?')


@functools.lru_cache(maxsize=None)
def version(path):
    with open(path, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


def stamp(path, pattern, repl):
    with open(path, encoding='utf-8') as f:
        old = f.read()
    try:
        new = pattern.sub(repl, old)
    except FileNotFoundError as e:
        raise SystemExit(f'{path}: image not found: {e.filename}')
    if new != old:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new)


def main():
    pages = sorted(set(glob.glob('**/index.html', recursive=True)) | {'404.html'})
    for p in pages:
        stamp(p, IMAGE, lambda m: f'{m.group(1)}?v={version(m.group(1))}' if m.group(1) else m.group(0))
    stamp('assets/build/styles.min.css', CSS_IMAGE, lambda m: f'{m.group(1)}../{m.group(2)}?v={version("assets/" + m.group(2))}')
    print(f'image versions: {version.cache_info().currsize} images stamped across {len(pages)} pages')


if __name__ == '__main__':
    main()
