"""Case-study and article cards, shared by the /work/ and /insights/ pages (tools/build_content.py)
and the home page sections "Selected work" and "Latest insights" (EN in tools/build.sh, AR in tools/build_ar.py).

The home sections only reuse what is already published: each case study's poster image, tag and name,
and each article's kicker, title and description. Nothing is written here that is not on those pages.
"""
import html, math, re
import cases_data as cd
import insights_data as idata

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
HOME_INSIGHTS = 3  # newest articles shown on the home page

# Home page section labels (the rest comes from cases_data.UI / insights_data.UI)
UI = {
    "en": {"work_eyebrow": "Case studies", "ins_eyebrow": "Insights", "ins_h2": "Latest insights"},
    "ar": {"work_eyebrow": "دراسات الحالة", "ins_eyebrow": "مقالات", "ins_h2": "أحدث المقالات"},
}


def base(lang):
    return '/ar/' if lang == 'ar' else '/'


def plain(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s))


def esc(s):
    return html.escape(html.unescape(s), quote=True)


def work_path(lang, slug=None):
    return base(lang) + 'work/' + (slug + '/' if slug else '')


def ins_path(lang, slug=None):
    return base(lang) + 'insights/' + (slug + '/' if slug else '')


def words(a, lang):
    p = a[lang]
    parts = p['short'] + [p['h1']]
    for h2, items in p['sections']:
        parts.append(h2)
        for x in items:
            if isinstance(x, tuple) and x[0] == 'table':
                parts += [x[1]] + x[2] + [cell for row in x[3] for cell in row]
            else:
                parts += x[1] if isinstance(x, tuple) else [x]
    parts += [q + ' ' + t for q, t in p['faq']]
    return len(plain(' '.join(parts)).split())


def case_card(lang, c, full=False):
    """The title is the link (its anchor text names the case study) and CSS stretches it over the whole card.
    full=True (service pages) uses the full headline instead of the short name."""
    p = c[lang]
    v = c["videos"][0][0]
    return f'''      <li class="case-card">
        <img src="/assets/work/{v}.webp" alt="{esc(c["videos"][0][2][1 if lang == "ar" else 0])}" width="720" height="1280" loading="lazy" decoding="async">
        <span class="case-card__meta"><span class="mono case-card__tag">{cd.TAGS[c["tag"]][1 if lang == "ar" else 0]}</span><a class="case-card__title" href="{work_path(lang, c["slug"])}">{p["h1"] if full else p["name"]}</a><span class="case-card__more" aria-hidden="true">{cd.UI[lang]["read"]} {ARROW}</span></span>
      </li>'''


def article_card(lang, a):
    """Same pattern as case_card: the link's anchor text is the article title."""
    p, u = a[lang], idata.UI[lang]
    mins = max(1, math.ceil(words(a, lang) / 200))
    return f'''      <li class="post-card">
        <span class="mono post-card__kicker">{p["kicker"]} · {u["minutes"].format(n=mins)}</span>
        <a class="post-card__title" href="{ins_path(lang, a["slug"])}">{p["h1"]}</a>
        <span class="post-card__desc">{p["desc"]}</span>
        <span class="post-card__more" aria-hidden="true">{u["read"]} {ARROW}</span>
      </li>'''


def fmt_date(d, lang):
    y, m, day = d.split('-')
    months = (['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
              ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر'])
    return f'{int(day)} {months[1 if lang == "ar" else 0][int(m) - 1]} {y}'


def dates(lang, published, updated, extra=''):
    """Visible published / last-updated line (case studies and insights). Labels come from insights_data.UI."""
    u = idata.UI[lang]
    return (f'\n    <p class="post-meta mono">{extra}{u["published"]} <time datetime="{published}">{fmt_date(published, lang)}</time>'
            f' · {u["updated"]} <time datetime="{updated}">{fmt_date(updated, lang)}</time></p>')


def hub_dates(own, items):
    """(published, updated) of a hub page: its own dates, moved forward when one of its case studies or articles is newer."""
    return own["published"], max([own["updated"]] + [x["updated"] for x in items])


def latest(n=HOME_INSIGHTS):
    """Newest articles first (by published date; ties keep the order in insights_data.ARTICLES)."""
    return sorted(idata.ARTICLES, key=lambda a: a['published'], reverse=True)[:n]


def render_cases(lang):
    """Home page: the three case studies, linked one by one, plus a link to /work/."""
    u, h = cd.UI[lang], UI[lang]
    cards = '\n'.join(case_card(lang, c) for c in cd.CASES)
    return f'''<section class="case-more home-cases" id="case-studies" data-theme="dark" aria-labelledby="home-cases-h">
  <div class="wrap">
    <div class="sec-head sp-rel__head">
      <div>
        <p class="eyebrow mono"><span class="idx">●</span> {h["work_eyebrow"]}</p>
        <h2 class="h2" id="home-cases-h">{u["hub_cases_h2"]}</h2>
      </div>
      <a class="sp-rel__all" href="{work_path(lang)}">{u["all"]} {ARROW}</a>
    </div>
    <ul class="case-grid">
{cards}
    </ul>
  </div>
</section>'''


def render_insights(lang):
    """Home page: the newest articles, linked one by one, plus a link to /insights/."""
    u, h = idata.UI[lang], UI[lang]
    cards = '\n'.join(article_card(lang, a) for a in latest())
    return f'''<section class="case-more home-insights" id="insights" data-theme="dark" aria-labelledby="home-insights-h">
  <div class="wrap">
    <div class="sec-head sp-rel__head">
      <div>
        <p class="eyebrow mono"><span class="idx">●</span> {h["ins_eyebrow"]}</p>
        <h2 class="h2" id="home-insights-h">{h["ins_h2"]}</h2>
      </div>
      <a class="sp-rel__all" href="{ins_path(lang)}">{u["all"]} {ARROW}</a>
    </div>
    <ul class="post-grid post-grid--three">
{cards}
    </ul>
  </div>
</section>'''
