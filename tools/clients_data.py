"""Clients section (EN + AR): two rows of scrolling client logos.
Logos are made by tools/clients_logos.py (original colours on a transparent background in assets/clients/, plus a -lt file for light mode)."""
import hashlib, os
from PIL import Image

# slug, name (alt text). Order = display order; split into two rows.
CLIENTS = [
    ("pepsico", "PepsiCo"),
    ("ministry-of-commerce", "Ministry of Commerce, Industry and Investment Promotion"),
    ("talabat", "talabat"),
    ("vodafone", "Vodafone"),
    ("muscat-university", "Muscat University"),
    ("comex", "COMEX, Oman's official technology show"),
    ("number1", "Number 1, Mohamed Ramadan"),
    ("alsaada-group", "Alsaada Group"),
    ("sama-real-estate", "Sama Real Estate"),
    ("splash", "Splash at Centrepoint"),
    ("icem", "ICEM, International College of Engineering and Management"),
    ("seapearls", "seaPearls Gold and Diamond Jewellery"),
    ("bayan", "Bayan"),
    ("al-majd-cars", "Al-Majd Cars"),
    ("crystolight", "Crystolight"),
    ("careem", "Careem"),
    ("booking", "Booking.com"),
    ("qsd", "Qurm Stone Development"),
    ("wadi-degla", "Wadi Degla"),
    ("liquid-sky", "Liquid Sky restaurant and lounge"),
    ("al-hajis", "Al Hajis Perfumes"),
    ("gpo", "GPO Gaming PC Oman"),
    ("venice", "Venice Construction, Decor and Design"),
    ("doctor-station", "Doctor Station Dental Clinic"),
    ("lu2lu2", "Lu2Lu2 Beauty Spa"),
    ("plamore", "Plamore Manufacture"),
    ("spine-line", "Spine Line Chiropractic Care"),
    ("sip", "S.I.P Stable Investment Projects"),
    ("kely", "Kely Marketing"),
    ("cc", "CC"),
]

EN = {"eyebrow": "Our clients", "h2a": "Brands that grow", "h2b": "with io2.",
      "lead": "From government and education to retail, real estate, hospitality and technology, businesses across Oman work with io2 on their marketing.",
      "label": "Client logos"}
AR = {"eyebrow": "عملاؤنا", "h2a": "علامات تنمو", "h2b": "مع io2.",
      "lead": "من الجهات الحكومية والتعليم إلى التجزئة والعقارات والضيافة والتقنية، تعمل شركات في أنحاء عُمان مع io2 في تسويقها.",
      "label": "شعارات العملاء"}

ROOT = os.path.join(os.path.dirname(__file__), '..')
MIN_TRACK = 2800  # px: a track must be wider than any screen, or the loop shows an empty gap
AREA = 8200  # visual size: every logo gets about the same area, so wide and square marks look balanced


def size(path):
    w, h = Image.open(os.path.join(ROOT, path)).size
    r = w / h
    dh = min(76, (AREA / r) ** .5)
    dw = min(190, dh * r)
    return round(dw), round(dw / r)


def logo_rows(logos, folder, prefix="assets/", count=2):
    """Scrolling rows of logos; each track is repeated once (aria-hidden) for the seamless loop, so a
    track must be wider than the screen (short rows are repeated up to MIN_TRACK). logos: [(slug, alt)], images at assets/<folder>/<slug>.webp.
    Also used by the design section's logo strip."""
    per = -(-len(logos) // count)
    rows = []
    for n, row in enumerate(logos[k:k + per] for k in range(0, len(logos), per)):
        est = sum(size(f'assets/{folder}/{slug}.webp')[0] + 120 for slug, _ in row)  # logo + padding + gap, desktop
        row = row * -(-MIN_TRACK // est)  # repeat short rows so a track always covers the widest screen (no gap in the loop)
        def items(hidden):
            out = []
            for slug, name in row:
                w, h = size(f'assets/{folder}/{slug}.webp')
                alt = '' if hidden else name
                v = hashlib.md5(open(os.path.join(ROOT, f'assets/{folder}/{slug}.webp'), 'rb').read()).hexdigest()[:8]  # cache-bust: logos are cached for a month
                img = f'<img src="{prefix}{folder}/{slug}.webp?v={v}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async">'
                lt = os.path.join(ROOT, f'assets/{folder}/{slug}-lt.webp')
                if os.path.exists(lt):  # colour logo: a second file tuned for light mode (CSS shows one of the two, so both carry the name)
                    vl = hashlib.md5(open(lt, 'rb').read()).hexdigest()[:8]
                    img = img.replace('<img ', '<img class="logo-dk" ') + f'<img class="logo-lt" src="{prefix}{folder}/{slug}-lt.webp?v={vl}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async">'
                out.append(f'<li>{img}</li>')
            return ''.join(out)
        rows.append(f'''    <div class="clients__row{' clients__row--rev' if n else ''}">
      <ul class="clients__track">{items(False)}</ul>
      <ul class="clients__track" aria-hidden="true">{items(True)}</ul>
    </div>''')
    return chr(10).join(rows)


def render(d, prefix="assets/"):
    rows = logo_rows(CLIENTS, 'clients', prefix)
    return f'''<section class="clients" id="clients" data-theme="dark" aria-label="{d["label"]}">
  <div class="wrap clients__head">
    <p class="eyebrow mono"><span class="idx">●</span> {d["eyebrow"]}</p>
    <h2 class="h2"><span class="split">{d["h2a"]}</span><br><span class="slash" aria-hidden="true"></span><span class="split">{d["h2b"]}</span></h2>
    <p class="lead">{d["lead"]}</p>
  </div>
  <div class="clients__rows">
{rows}
  </div>
</section>'''
