"""Design section (EN + AR): brand identity and campaign design projects, a click-through image gallery,
and a scrolling strip of logos in the same style as the clients section.
Images are made by tools/design_images.py from ../io2 portfolio/design/<slug>/NN.jpg into assets/design/
(<slug>/cover.webp, <slug>/NN.webp, their -480 / -720 copies, logos/<slug>.webp). Run that script before tools/build.sh: the build reads the image sizes."""
import os, re
from html import escape
from PIL import Image
from clients_data import logo_rows

TAGS = {
    "identity": ("Brand identity", "هوية العلامة"),
    "strategy": ("Brand strategy and identity", "استراتيجية العلامة وهويتها"),
    "campaign": ("Campaign concept", "فكرة حملة"),
    "logos": ("Logo design", "تصميم الشعارات"),
}

CREDIT = ("Mostafa Aboulnour", "مصطفى أبو النور")
# full credit shown inside a project's gallery when more people worked on it (the card keeps CREDIT)
GALLERY_CREDIT = {
    "shifters": ("Mostafa Aboulnour with Brandskool", "مصطفى أبو النور مع Brandskool"),
    "logos-marks": ("Sadik Mohamed and Mostafa Aboulnour", "صادق محمد ومصطفى أبو النور"),
}

# slug, EN title, AR title, tag, source images (first one is the cover; all of them open in the gallery)
DESIGN = [
    ("colanium", "Colanium", "Colanium", "identity", [2, 4, 7, 8, 9, 11, 13]),
    ("shifters", "Shifters Podcast", "بودكاست Shifters", "strategy", [1, 4, 8, 10, 12, 17, 18, 19]),
    ("cardoo-spotify", "cardoo x Spotify", "cardoo x Spotify", "campaign", [11, 13, 15, 17, 18, 19, 1]),
    ("khebrio", "Khebrio", "Khebrio", "identity", [6, 3, 2, 8, 10, 11, 14]),
    ("madinet-eldahab", "Madinet Eldahab", "مدينة الذهب", "identity", [14, 2, 6, 9, 12, 15]),
    ("nancy-jewellery", "Nancy Jewellery", "مجوهرات نانسي", "identity", [11, 2, 7, 9, 10, 12]),
    ("creative-multi-solutions", "Creative Multi Solutions", "Creative Multi Solutions", "identity", [4, 1, 6, 8, 11, 14]),
    ("smash-padel", "Smash Padel Club", "نادي Smash Padel", "identity", [3, 6, 7, 9, 10, 12]),
    ("logos-marks", "Logos and marks, 2026", "شعارات وعلامات 2026", "logos", [9, 5, 3, 13, 17, 21, 23, 25, 27, 29, 7, 19, 15, 11]),
]

# logo strip: slug, name (alt text), source project, source image. Marks are keyed off their plain background.
LOGOS = [
    ("noir-essence", "Noir Essence", "logos-marks", 2),
    ("educater", "educater", "logos-marks", 4),
    ("twenty-two-cafe", "Twenty Two Cafe", "logos-marks", 6),
    ("hogbit", "Hogbit", "logos-marks", 8),
    ("colanium", "Colanium", "logos-marks", 10),
    ("the-boyz", "The Boyz", "logos-marks", 12),
    ("the-north", "The North", "logos-marks", 14),
    ("svf-league", "SVF League", "logos-marks", 16),
    ("next-red", "Next Red", "logos-marks", 18),
    ("mama-toys", "Mama Toys", "logos-marks", 20),
    ("rizz", "Rizz", "logos-marks", 22),
    ("yusr", "yusr", "logos-marks", 24),
    ("imovo", "imovo", "logos-marks", 26),
    ("revai", "Revai", "logos-marks", 28),
    ("madinet-eldahab", "Madinet Eldahab", "madinet-eldahab", 2),
]

EN = {"lang": 0, "eyebrow": "Design work", "h2a": "Brands we built.", "h2b": "Identity to campaign.",
      "lead": "Brand identities, logos and campaign concepts from our design team. Tap a project to see more of it.",
      "by": "Design", "open": "View project", "label": "Design projects", "logos": "Logos and marks",
      "close": "Close gallery", "pnext": "Next image", "pprev": "Previous image", "all": "See all design work"}
AR = {"lang": 1, "eyebrow": "أعمال التصميم", "h2a": "علامات صمّمناها.", "h2b": "من الهوية إلى الحملة.",
      "lead": "هويات بصرية وشعارات وأفكار حملات من فريق التصميم لدينا. اضغط على أي مشروع لمشاهدة المزيد منه.",
      "by": "تصميم", "open": "عرض المشروع", "label": "مشاريع التصميم", "logos": "شعارات وعلامات",
      "close": "إغلاق المعرض", "pnext": "الصورة التالية", "pprev": "الصورة السابقة", "all": "شاهد كل أعمال التصميم"}

# the /design/ and /ar/design/ pages (built by tools/build_services.py)
PAGE = {
    "en": {"title": "Brand Identity and Design Work | io2 Agency, Muscat",
           "desc": "Brand identities, logos and campaign concepts designed by io2 in Muscat, Oman, for brands in fashion, beauty, jewellery, real estate, sport and more.",
           "crumb": "Design", "eyebrow": "Design work", "h1": "Brand identity and design work.",
           "intro": "Logos, visual identities and campaign concepts from our design team in Muscat. Tap any project to see more of it.",
           "service": "Our branding service",
           "ad_eyebrow": "Meet the art director", "ad_role": "Art Director, io2",
           "ad_p": "Mostafa leads the look of every brand io2 works on, from the first logo sketch to the full identity and the campaign creative that puts it to work. The projects on this page come from his desk.",
           "ad_alt": "Portrait of Mostafa Aboulnour, art director at io2",
           "cta_h2": "Need a brand identity?",
           "cta_p": "We design logos, brand identities and campaign creative for businesses in Oman and the GCC, then put them to work in your marketing.",
           # FAQ (FAQPage schema). Answers only restate copy already on the site: this page and the Branding &amp; Identity
           # service page (tools/service_pages_data.py, "brand"). No new numbers, no client names.
           "faq_h2": "Questions about our design work",
           "faq": [
               ("What design work does io2 do?", "Logos, visual identities and campaign concepts. We design logos, brand identities and campaign creative for businesses in Oman and the GCC, then put them to work in your marketing. See our <a href=\"/services/branding/\">Branding &amp; Identity</a> service."),
               ("Who leads io2's design work?", "Mostafa Aboulnour, Art Director at io2. He leads the look of every brand io2 works on, from the first logo sketch to the full identity and the campaign creative that puts it to work. The projects on this page come from his desk."),
               ("What sectors are the projects on this page from?", "Brand identities, logos and campaign concepts for brands in fashion, beauty, jewellery, real estate, sport and more. Tap any project to see more of it."),
               ("What does a brand identity project include?", "Brand strategy, naming and tagline, a logo with Arabic and English versions that work at every size, a visual identity (colours, typography, imagery and graphic elements designed as one system), brand guidelines, and brand applications such as stationery, packaging, signage and social media templates."),
               ("How long does a branding project take?", "A full identity usually takes several weeks, depending on the scope and the number of review rounds. We share a timeline at the start."),
               ("Do you design bilingual logos?", "Yes. We design the Arabic and English versions together so both feel like the same brand."),
               ("Can you refresh our brand instead of starting over?", "Yes. If your brand is already recognised, we can modernise the logo and identity while keeping what customers already know."),
           ]},
    "ar": {"title": "أعمال الهوية البصرية والتصميم | io2، مسقط",
           "desc": "هويات بصرية وشعارات وأفكار حملات صمّمتها io2 في مسقط، عُمان، لعلامات في الأزياء والتجميل والمجوهرات والعقارات والرياضة وغيرها.",
           "crumb": "التصميم", "eyebrow": "أعمال التصميم", "h1": "أعمال الهوية البصرية والتصميم.",
           "intro": "شعارات وهويات بصرية وأفكار حملات من فريق التصميم لدينا في مسقط. اضغط على أي مشروع لمشاهدة المزيد منه.",
           "service": "خدمة الهوية البصرية",
           "ad_eyebrow": "تعرّف على المدير الفني", "ad_role": "المدير الفني، io2",
           "ad_p": "يقود مصطفى الشكل البصري لكل علامة تعمل عليها io2، من أول رسم للشعار إلى الهوية الكاملة ومواد الحملات التي توظّفها. المشاريع في هذه الصفحة من تصميمه.",
           "ad_alt": "صورة مصطفى أبو النور، المدير الفني في io2",
           "cta_h2": "تحتاج إلى هوية لعلامتك؟",
           "cta_p": "نصمّم الشعارات والهويات البصرية ومواد الحملات للشركات في عُمان والخليج، ثم نوظّفها في تسويقك.",
           "faq_h2": "أسئلة عن أعمال التصميم",
           "faq": [
               ("ما أعمال التصميم التي تقدّمها io2؟", "شعارات وهويات بصرية وأفكار حملات. نصمّم الشعارات والهويات البصرية ومواد الحملات للشركات في عُمان والخليج، ثم نوظّفها في تسويقك. اطّلع على خدمة <a href=\"/ar/services/branding/\">الهوية التجارية والعلامة</a>."),
               ("من يقود أعمال التصميم في io2؟", "مصطفى أبو النور، المدير الفني في io2. يقود الشكل البصري لكل علامة تعمل عليها io2، من أول رسم للشعار إلى الهوية الكاملة ومواد الحملات التي توظّفها. المشاريع في هذه الصفحة من تصميمه."),
               ("من أي قطاعات المشاريع في هذه الصفحة؟", "هويات بصرية وشعارات وأفكار حملات لعلامات في الأزياء والتجميل والمجوهرات والعقارات والرياضة وغيرها. اضغط على أي مشروع لمشاهدة المزيد منه."),
               ("ماذا يشمل مشروع الهوية التجارية؟", "استراتيجية العلامة، والتسمية والشعار اللفظي، وشعار بنسختين عربية وإنجليزية يعمل بوضوح في كل الأحجام، وهوية بصرية (الألوان والخطوط والصور والعناصر الجرافيكية كنظام واحد)، ودليل الهوية، وتطبيقات الهوية مثل المطبوعات والتغليف واللافتات وقوالب السوشال ميديا."),
               ("كم يستغرق مشروع الهوية التجارية؟", "تستغرق الهوية الكاملة عادةً عدة أسابيع حسب النطاق وعدد جولات المراجعة. نشاركك جدولاً زمنياً في البداية."),
               ("هل تصممون شعارات بالعربية والإنجليزية؟", "نعم. نصمم النسختين العربية والإنجليزية معاً لتبدوا علامة واحدة."),
               ("هل يمكن تحديث هويتنا بدلاً من البدء من جديد؟", "نعم. إذا كانت علامتك معروفة، يمكننا تحديث الشعار والهوية مع الحفاظ على ما يعرفه عملاؤك."),
           ]},
}

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


PREVIEW = 3  # projects shown on the home page; the rest are on /design/


ROOT = os.path.join(os.path.dirname(__file__), '..', 'assets')


def srcset(name, prefix):
    """srcset for assets/<name>.webp: its -480 and -720 copies when they exist, then the file itself at its real width."""
    out = [f'{prefix}{name}-{w}.webp {w}w' for w in (480, 720) if os.path.exists(f'{ROOT}/{name}-{w}.webp')]
    with Image.open(f'{ROOT}/{name}.webp') as im:
        return ', '.join(out + [f'{prefix}{name}.webp {im.width}w'])


def render(d, prefix="assets/", page=False):
    """Home page (page=False): heading, first PREVIEW projects and a link to the design page.
    Design page (page=True, under its own hero): every project, no heading."""
    i = d["lang"]
    credit = f'{d["by"]}: {CREDIT[i]}'
    cards = []
    for slug, en, ar, tag, imgs in (DESIGN if page else DESIGN[:PREVIEW]):
        assert re.fullmatch(r'[a-z0-9-]+', slug)  # data-images is split on spaces
        title = escape((en, ar)[i])
        srcs = ' '.join(f'{prefix}design/{slug}/{k:02d}.webp' for k in range(1, len(imgs) + 1))
        sets = ' | '.join(srcset(f'design/{slug}/{k:02d}', prefix) for k in range(1, len(imgs) + 1))
        cards.append(f'''      <li class="design__item">
        <button type="button" class="design__card" data-images="{srcs}" data-srcsets="{sets}" data-title="{title}" data-credit="{d["by"]}: {escape(GALLERY_CREDIT.get(slug, CREDIT)[i])}" aria-label="{d["open"]}: {title}">
          <img class="design__img" src="{prefix}design/{slug}/cover.webp" srcset="{srcset(f"design/{slug}/cover", prefix)}" sizes="(min-width: 1101px) 31vw, (min-width: 681px) 46vw, 92vw" alt="{title}, {TAGS[tag][i]}" width="900" height="506" loading="lazy" decoding="async">
          <span class="design__meta"><span class="mono design__tag">{TAGS[tag][i]} · {len(imgs)}</span><span class="design__title">{title}</span><span class="design__by">{credit}</span></span>
        </button>
      </li>''')
    rows = logo_rows([(slug, escape(name)) for slug, name, _, _ in LOGOS], 'design/logos', prefix, count=1)
    head = '' if page else f'''
    <div class="design__head">
      <p class="eyebrow mono"><span class="idx">●</span> {d["eyebrow"]}</p>
      <h2 class="h2"><span class="split">{d["h2a"]}</span><br><span class="slash" aria-hidden="true"></span><span class="split">{d["h2b"]}</span></h2>
      <p class="lead">{d["lead"]}</p>
    </div>'''
    more = '' if page else f'''
    <div class="design__more"><a class="btn btn--yellow btn--lg magnetic" href="design/"><span>{d["all"]}</span>{ARROW}</a></div>'''
    return f'''<section class="design{' design--page' if page else ''}" id="design" data-theme="dark" aria-label="{d["label"]}">
  <div class="wrap">{head}
    <ul class="design__grid">
{chr(10).join(cards)}
    </ul>{more}
    <h3 class="design__sub mono">{d["logos"]}</h3>
  </div>
  <div class="clients__rows design__logos" aria-label="{d["logos"]}">
{rows}
  </div>
  <dialog class="vbox gbox" aria-label="{d["label"]}">
    <div class="vbox__frame">
      <img class="gbox__img" sizes="(max-width: 680px) 92vw, min(1400px, calc(100vw - 150px))" alt="">
      <p class="vbox__title"><span class="gbox__title"></span> <span class="gbox__count mono" dir="ltr"></span><br><span class="gbox__by">{credit}</span></p>
    </div>
    <button type="button" class="vbox__close" aria-label="{d["close"]}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
    <button type="button" class="vbox__step vbox__step--prev" aria-label="{d["pprev"]}">{ARROW}</button>
    <button type="button" class="vbox__step vbox__step--next" aria-label="{d["pnext"]}">{ARROW}</button>
  </dialog>
</section>'''
