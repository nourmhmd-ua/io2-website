"""Generate the proof and content pages, EN + AR, with the same head, nav, menu and footer as the service pages:
  /work/, /work/<slug>/, /ar/work/, /ar/work/<slug>/              case studies + combined results (tools/cases_data.py, results_data.py, reviews_data.py)
  /insights/, /insights/<slug>/, /ar/insights/, /ar/insights/<slug>/  bilingual insights blog (tools/insights_data.py)
  /sitemap/, /ar/sitemap/                                          plain HTML site index: every page, by section (linked from the footer)
Run after build_services.py (build.sh does this)."""
import html, json, math, re, shutil
import build_services as bs
from build_services import SITE, ARROW, base, chrome, head, tail, crumbs_schema, crumbs_html, card, write, faq_schema, faq_section, path as svc_path
from service_pages_data import ORDER, PAGES as SVC_PAGES
import cases_data as cd
import design_data
import insights_data as idata
import results_data
from reviews_data import REVIEWS
from home_content import plain, esc, work_path, ins_path, words, case_card, article_card, fmt_date, dates, hub_dates  # shared with the home page sections

AGENCY = {"@id": SITE + "/#agency"}
VIDEO_DATE = "2026-10-29T12:00:00+04:00"  # same uploadDate as the home page's portfolio video list (tools/work_data.py)


def other(lang):
    return 'en' if lang == 'ar' else 'ar'


def svc_name(lang, key):
    return SVC_PAGES[key][lang]['name']


def svc_ref(lang, key):
    """Points at the Service node on the matching service page (its @id is <page url>#service, see build_services.service_page)."""
    url = SITE + svc_path(lang, key)
    return {"@type": "Service", "@id": url + "#service", "name": plain(svc_name(lang, key)), "url": url}


def check(page, where):
    assert '—' not in page, f'em dash in {where}'
    for m in re.finditer(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', page, re.S):
        json.loads(m.group(1))


def warn_len(where, title, desc):
    tl, dl = len(plain(title)), len(plain(desc))
    if tl > 60 or dl > 160:
        print(f'  warn {where}: title {tl} chars, description {dl} chars')


def as_article(page):
    return page.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">', 1)


def cta(lang, h2, p, src, extra=''):
    return f'''<section class="sp-cta" data-theme="yellow">
  <div class="wrap sp-cta__in">
    <h2 class="h2">{h2}</h2>
    <p>{p}</p>
    <div class="sp-cta__btns">
      <a href="{base(lang)}#consultation" class="btn btn--dark btn--lg" data-calendly data-src="{src}"><span>{cd.UI[lang]["book"]}</span>{ARROW}</a>{extra}
    </div>
  </div>
</section>'''


def hero(lang, trail, eyebrow, h1, lead, extra=''):
    return f'''<section class="sp-hero sp-hero--hub" id="top" data-theme="dark">
  <div class="sp-hero__glow" aria-hidden="true"></div>
  <div class="wrap">
    {crumbs_html(lang, trail)}
    <p class="eyebrow mono"><span class="idx">io2</span> {eyebrow}</p>
    <h1 class="sp-hero__title">{h1}</h1>
    <p class="sp-hero__lead">{lead}</p>{extra}
  </div>
</section>'''


def page(lang, title, desc, url, alt_url, schema, body_html):
    ga, nav, menu, foot, ver = chrome(lang, alt_url.replace(SITE, ''))
    out = head(lang, title, desc, url, alt_url, ver, schema, ga) + f'''{nav}

{menu}

<main id="main">
{body_html}
</main>

''' + tail(foot)
    return out, ver


# ---------------------------------------------------------------- case studies

def review_schema(r, lang):
    return {"@type": "Review", "itemReviewed": AGENCY, "reviewBody": r.get(lang) or r.get('en'),
            "author": {"@type": "Person", "name": r["name"], **({"worksFor": {"@type": "Organization", "name": r["company"]}} if r.get("company") else {})},
            **({"reviewRating": {"@type": "Rating", "ratingValue": r["rating"], "bestRating": 5}} if r.get("rating") else {}),
            **({"datePublished": r["date"]} if r.get("date") else {})}


def case_page(lang, c):
    u, p = cd.UI[lang], c[lang]
    i = 1 if lang == 'ar' else 0
    url, alt = SITE + work_path(lang, c["slug"]), SITE + work_path(other(lang), c["slug"])
    trail = [(u['home'], base(lang)), (u['work'], work_path(lang)), (p['name'], work_path(lang, c["slug"]))]
    videos = [{"@type": "VideoObject", "name": f'{n[i]} | io2', "description": plain(p['intro']),
               "thumbnailUrl": f"{SITE}/assets/work/{v}.webp", "contentUrl": f"{SITE}/assets/work/{v}.mp4",
               "uploadDate": VIDEO_DATE, "duration": f"PT{sec}S", "inLanguage": lang, "publisher": AGENCY}
              for v, sec, n in c["videos"]]
    art = {"@type": "Article", "@id": url + "#article", "headline": plain(p['h1']), "description": plain(p['desc']),
           "url": url, "inLanguage": lang, "datePublished": c["published"], "dateModified": c["updated"],
           "image": f"{SITE}/assets/work/{c['videos'][0][0]}.webp", "author": AGENCY, "publisher": AGENCY,
           "mainEntityOfPage": url, "video": videos,
           "about": [svc_ref(lang, k) for k in c["services"]],
           "mentions": [AGENCY] + ([{"@type": "Organization", "name": c["client"][i]}] if c["client"] else [])}
    faq = p["faq"] + u["faq_common"]
    graph = [art, crumbs_schema(trail), faq_schema(faq)]
    if c.get("quote"):
        q = c["quote"]
        graph.append(review_schema({"name": q["name"], "company": c["client"][0] if c["client"] else None, "en": q["en"], "ar": q.get("ar")}, lang))
    schema = {"@context": "https://schema.org", "@graph": graph}

    total = sum(sec for _, sec, _ in c["videos"])
    svc_links = ', '.join(f'<a href="{svc_path(lang, k)}">{svc_name(lang, k)}</a>' for k in c["services"])
    facts = f'''
    <dl class="case-facts">
      <div><dt class="mono">{u["client"]}</dt><dd>{p["client_label"]}</dd></div>
      <div><dt class="mono">{u["format"]}</dt><dd>{u["format_v"]}, {u["seconds"].format(n=total) if len(c["videos"]) == 1 else " + ".join(u["seconds"].format(n=s) for _, s, _ in c["videos"])}</dd></div>
      <div><dt class="mono">{u["services"]}</dt><dd>{svc_links}</dd></div>
    </dl>{dates(lang, c["published"], c["updated"])}'''
    figs = '\n'.join(f'''      <figure class="case-video">
        <video controls playsinline preload="none" poster="/assets/work/{v}.webp" width="720" height="1280" aria-label="{esc(n[i])}">
          <source src="/assets/work/{v}.mp4" type="video/mp4">
        </video>
        <figcaption>{n[i]}</figcaption>
      </figure>''' for v, _, n in c["videos"])
    made = '\n'.join(f'      <p>{x}</p>' for x in p["made"])
    business = '\n'.join(f'        <li>{x}</li>' for x in p["business"])
    brief = f'\n      <h2>{u["brief_h2"]}</h2>\n      <p>{c["brief"][lang]}</p>' if c.get("brief") else ''
    results = ''
    if c.get("results"):
        stats = ''.join(f'<div class="stat"><b dir="ltr">{fig}</b><span>{(en, ar)[i]}</span></div>' for fig, en, ar in c["results"])
        results = f'''
<section class="results" data-theme="dark">
  <div class="wrap">
    <div class="results__head"><h2 class="h2">{u["results_h2"]}</h2></div>
    <div class="stats results__stats">{stats}</div>
    <p class="results__note">{c["source"][i]}</p>
  </div>
</section>'''
    quote = ''
    if c.get("quote"):
        q = c["quote"]
        quote = f'''
<section class="case-quote" data-theme="indigo">
  <div class="wrap">
    <figure>
      <blockquote><p>{q.get(lang) or q["en"]}</p></blockquote>
      <figcaption><b>{q["name"]}</b>, {q["role_ar"] if lang == "ar" else q["role_en"]}</figcaption>
    </figure>
  </div>
</section>'''
    steps = '\n'.join(f'      <li class="sp-step"><span class="mono sp-step__n">{n:02d}</span><h3>{t}</h3><p>{d}</p></li>'
                      for n, (t, d) in enumerate(u['how'], 1))
    more = '\n'.join(case_card(lang, x) for x in cd.CASES if x is not c)
    body = f'''{hero(lang, trail, u["eyebrow"], p["h1"], p["intro"], facts)}

<section class="case-media" data-theme="dark" aria-label="{u["watch"]}">
  <div class="wrap">
    <div class="case-media__grid{' case-media__grid--two' if len(c["videos"]) > 1 else ''}">
{figs}
    </div>
    <p class="case-media__note mono">{u["video_note"]}</p>
  </div>
</section>

<section class="prose-sec" data-theme="light">
  <div class="wrap">
    <div class="prose">{brief}
      <h2>{u["made_h2"]}</h2>
{made}
      <h2>{u["why_h2"]}</h2>
      <p>{p["why"]}</p>
      <h2>{u["business_h2"]}</h2>
      <ul>
{business}
      </ul>
    </div>
  </div>
</section>
{results}{quote}
{results_data.render_combined(lang, u["combined_h2"], u["combined_scope"])}

<section class="sp-steps" data-theme="indigo">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow mono"><span class="idx">●</span> {u["how_eyebrow"]}</p>
      <h2 class="h2">{u["how_h2"]}</h2>
    </div>
    <ol class="sp-steps__list">
{steps}
    </ol>
  </div>
</section>

{faq_section(u["faq_h2"], faq)}

{cta(lang, u["cta_h2"], u["cta_p"], "case-" + c["slug"], f'{chr(10)}      <a href="{svc_path(lang, "content")}" class="sp-cta__wa">{u["service_link"]}</a>')}

<section class="case-more" data-theme="dark">
  <div class="wrap">
    <div class="sec-head sp-rel__head">
      <h2 class="h2">{u["more_h2"]}</h2>
      <a class="sp-rel__all" href="{work_path(lang)}">{u["all"]} {ARROW}</a>
    </div>
    <ul class="case-grid">
{more}
    </ul>
  </div>
</section>'''
    warn_len(f'{lang}/work/{c["slug"]}', p['title'], p['desc'])
    out, ver = page(lang, p['title'], p['desc'], url, alt, schema, body)
    return as_article(out), ver


def work_hub(lang):
    u = cd.UI[lang]
    i = 1 if lang == 'ar' else 0
    url, alt = SITE + work_path(lang), SITE + work_path(other(lang))
    trail = [(u['home'], base(lang)), (u['work'], work_path(lang))]
    pub, upd = hub_dates(cd.HUB_DATES, cd.CASES)
    graph = [{"@type": "CollectionPage", "@id": url + "#page", "url": url, "name": plain(u['hub_title']),
              "description": plain(u['hub_desc']), "inLanguage": lang, "about": AGENCY,
              "datePublished": pub, "dateModified": upd,
              "mainEntity": {"@type": "ItemList", "itemListElement": [
                  {"@type": "ListItem", "position": n, "url": SITE + work_path(lang, c["slug"]), "name": plain(c[lang]['h1'])}
                  for n, c in enumerate(cd.CASES, 1)]}},
             crumbs_schema(trail), faq_schema(u['hub_faq'])]
    reviews = ''
    if REVIEWS:
        rated = [r["rating"] for r in REVIEWS if r.get("rating")]
        node = {"@id": SITE + "/#agency", "@type": ["MarketingAgency", "LocalBusiness"], "name": "io2 Agency",
                "review": [review_schema(r, lang) for r in REVIEWS]}
        if rated:
            node["aggregateRating"] = {"@type": "AggregateRating", "ratingValue": round(sum(rated) / len(rated), 1),
                                       "reviewCount": len(rated), "bestRating": 5}
        graph.append(node)
        items = '\n'.join(f'''      <figure class="review">
        <blockquote><p>{r.get(lang) or r["en"]}</p></blockquote>
        <figcaption><b>{r["name"]}</b>{", " + (r.get("role_ar") if lang == "ar" else r.get("role_en")) if (r.get("role_ar") if lang == "ar" else r.get("role_en")) else ""}{", " + r["company"] if r.get("company") else ""}</figcaption>
      </figure>''' for r in REVIEWS)
        reviews = f'''
<section class="reviews" data-theme="light">
  <div class="wrap">
    <h2 class="h2">{u["reviews_h2"]}</h2>
    <div class="reviews__grid">
{items}
    </div>
  </div>
</section>'''
    schema = {"@context": "https://schema.org", "@graph": graph}
    cards = '\n'.join(case_card(lang, c) for c in cd.CASES)
    res = results_data.render(results_data.AR if lang == 'ar' else results_data.EN, '/assets/', cases_block=False)
    res += '\n\n' + results_data.render_industry(lang)  # homepage figures, industry labels only, not linked to any case study
    body = f'''{hero(lang, trail, u["work"], u["hub_h1"], u["hub_intro"], dates(lang, pub, upd))}

<section class="case-more case-more--hub" data-theme="dark">
  <div class="wrap">
    <h2 class="h2">{u["hub_cases_h2"]}</h2>
    <ul class="case-grid">
{cards}
    </ul>
  </div>
</section>

{res}
{reviews}
{faq_section(u["hub_faq_h2"], u["hub_faq"])}

{cta(lang, u["cta_h2"], u["cta_p"], "work-hub")}'''
    warn_len(f'{lang}/work', u['hub_title'], u['hub_desc'])
    return page(lang, u['hub_title'], u['hub_desc'], url, alt, schema, body)


# ---------------------------------------------------------------- insights

def author(lang):
    A = idata.AUTHOR
    if not A:
        return AGENCY, idata.UI[lang]['team']
    person = {"@type": "Person", "name": A['name'], "jobTitle": A.get('role_en'), "worksFor": AGENCY}
    if A.get('url'):
        person['sameAs'] = [A['url']]
    name = A.get('name_ar', A['name']) if lang == 'ar' else A['name']
    role = A.get('role_ar' if lang == 'ar' else 'role_en')
    return person, name + (f', {role}' if role else '')


def block(x):
    if isinstance(x, tuple) and x[0] == 'ul':
        return '      <ul>\n' + '\n'.join(f'        <li>{li}</li>' for li in x[1]) + '\n      </ul>'
    if isinstance(x, tuple) and x[0] == 'table':
        _, caption, heads, rows = x
        th = ''.join(f'<th scope="col">{t}</th>' for t in heads)
        trs = '\n'.join(f'            <tr><th scope="row">{r[0]}</th>' + ''.join(f'<td>{t}</td>' for t in r[1:]) + '</tr>' for r in rows)
        return f'''      <div class="table-wrap" role="region" aria-label="{esc(caption)}" tabindex="0">
        <table>
          <caption>{caption}</caption>
          <thead>
            <tr>{th}</tr>
          </thead>
          <tbody>
{trs}
          </tbody>
        </table>
      </div>'''
    return f'      <p>{x}</p>'


def article_page(lang, a):
    u, p = idata.UI[lang], a[lang]
    url, alt = SITE + ins_path(lang, a["slug"]), SITE + ins_path(other(lang), a["slug"])
    trail = [(u['home'], base(lang)), (u['insights'], ins_path(lang)), (p['h1'], ins_path(lang, a["slug"]))]
    who_schema, who = author(lang)
    mins = max(1, math.ceil(words(a, lang) / 200))
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": url + "#article", "headline": plain(p['h1']), "description": plain(p['desc']),
         "url": url, "mainEntityOfPage": url, "inLanguage": lang, "datePublished": a['published'], "dateModified": a['updated'],
         "author": who_schema, "publisher": AGENCY, "image": SITE + "/og-image.png", "wordCount": words(a, lang),
         "isPartOf": {"@type": "Blog", "@id": SITE + ins_path(lang) + "#blog"},
         "about": [svc_ref(lang, k) for k in a['services']], "mentions": [AGENCY],
         "abstract": plain(' '.join(p['short']))},
        faq_schema(p['faq']),
        crumbs_schema(trail),
    ]}
    short = '\n'.join(f'        <li>{x}</li>' for x in p['short'])
    secs = '\n'.join(f'      <h2>{h2}</h2>\n' + '\n'.join(block(x) for x in items) for h2, items in p['sections'])
    faq = '\n'.join(f'      <details><summary>{q}</summary><p>{t}</p></details>' for q, t in p['faq'])
    rel = '\n'.join(card(lang, ORDER.index(k) + 1, k, bs.UI[lang]['more']) for k in a['services'])
    more = '\n'.join(article_card(lang, x) for x in idata.ARTICLES if x is not a)
    more_sec = f'''
<section class="case-more" data-theme="dark">
  <div class="wrap">
    <div class="sec-head sp-rel__head">
      <h2 class="h2">{u["more"]}</h2>
      <a class="sp-rel__all" href="{ins_path(lang)}">{u["insights"]} {ARROW}</a>
    </div>
    <ul class="post-grid">
{more}
    </ul>
  </div>
</section>''' if more else ''
    meta = dates(lang, a["published"], a["updated"], f'{u["by"]} {who} · ').replace('</p>', f' · {u["minutes"].format(n=mins)}</p>')
    body = f'''{hero(lang, trail, p["kicker"], p["h1"], plain(p["desc"]), meta)}

<article class="prose-sec" data-theme="light">
  <div class="wrap">
    <div class="prose">
      <aside class="tldr" aria-label="{u["short"]}">
        <p class="mono tldr__h">{u["short"]}</p>
        <ul>
{short}
        </ul>
      </aside>
{secs}
    </div>
  </div>
</article>

<section class="faq" id="faq" data-theme="light">
  <div class="wrap faq__wrap">
    <div>
      <h2 class="h2">{u["faq_h2"]}</h2>
    </div>
    <div class="faq__list">
{faq}
    </div>
  </div>
</section>

{cta(lang, u["cta_h2"], u["cta_p"], "insight-" + a["slug"])}

<section class="services sp-rel" data-theme="light">
  <div class="wrap">
    <div class="sec-head sp-rel__head">
      <h2 class="h2">{u["related"]}</h2>
      <a class="sp-rel__all" href="{svc_path(lang)}">{bs.UI[lang]["all"]} {ARROW}</a>
    </div>
    <div class="svc-grid">
{rel}
    </div>
  </div>
</section>
{more_sec}'''
    warn_len(f'{lang}/insights/{a["slug"]}', p['title'], p['desc'])
    out, ver = page(lang, p['title'], p['desc'], url, alt, schema, body)
    return as_article(out), ver


def insights_hub(lang):
    u = idata.UI[lang]
    url, alt = SITE + ins_path(lang), SITE + ins_path(other(lang))
    trail = [(u['home'], base(lang)), (u['insights'], ins_path(lang))]
    pub, upd = hub_dates(idata.HUB_DATES, idata.ARTICLES)
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "Blog", "@id": url + "#blog", "url": url, "name": plain(u['hub_title']), "description": plain(u['hub_desc']),
         "inLanguage": lang, "publisher": AGENCY, "datePublished": pub, "dateModified": upd,
         "blogPost": [{"@type": "BlogPosting", "headline": plain(a[lang]['h1']), "url": SITE + ins_path(lang, a['slug']),
                       "datePublished": a['published'], "dateModified": a['updated']} for a in idata.ARTICLES]},
        crumbs_schema(trail), faq_schema(u['hub_faq'])]}
    cards = '\n'.join(article_card(lang, a) for a in idata.ARTICLES)
    body = f'''{hero(lang, trail, u["insights"], u["hub_h1"], u["hub_intro"], dates(lang, pub, upd))}

<section class="case-more case-more--hub" data-theme="dark">
  <div class="wrap">
    <ul class="post-grid">
{cards}
    </ul>
  </div>
</section>

{faq_section(u["hub_faq_h2"], u["hub_faq"])}

{cta(lang, u["cta_h2"], u["cta_p"], "insights-hub")}'''
    warn_len(f'{lang}/insights', u['hub_title'], u['hub_desc'])
    return page(lang, u['hub_title'], u['hub_desc'], url, alt, schema, body)


# ---------------------------------------------------------------- site index (/sitemap/)

SITE_INDEX = {
    "en": {"title": "Site Index: Every Page on io2.agency | io2",
           "desc": "Every page on io2.agency in one list, by section: services, case studies, insights and design work. Each page is also in Arabic.",
           "crumb": "Site index", "h1": "Site index",
           "intro": "Every page on this site, grouped by section. Each page is also available in Arabic.",
           "main": "Main pages", "home": "Home", "other": "This index in Arabic", "other_t": "فهرس الموقع بالعربية",
           "xml": "For search engines: the XML sitemap"},
    "ar": {"title": "فهرس الموقع: كل صفحات io2.agency | io2",
           "desc": "كل صفحات io2.agency في قائمة واحدة حسب القسم: الخدمات ودراسات الحالة والمقالات وأعمال التصميم. كل صفحة متاحة بالإنجليزية أيضًا.",
           "crumb": "فهرس الموقع", "h1": "فهرس الموقع",
           "intro": "كل صفحات هذا الموقع، مرتبة حسب القسم. كل صفحة متاحة بالإنجليزية أيضًا.",
           "main": "الصفحات الرئيسية", "home": "الرئيسية", "other": "هذا الفهرس بالإنجليزية", "other_t": "Site index in English",
           "xml": "لمحركات البحث: خريطة الموقع بصيغة XML"},
}


def site_index_sections(lang):
    """(heading, [(name, path), ...]) for every page of the site in one language, in sitemap order."""
    t, b = SITE_INDEX[lang], base(lang)
    svc_ui, dp = bs.UI[lang], design_data.PAGE[lang]
    return [
        (t["main"], [(t["home"], b), (svc_ui["services"], svc_path(lang)), (cd.UI[lang]["work"], work_path(lang)),
                     (idata.UI[lang]["insights"], ins_path(lang)), (dp["crumb"], b + 'design/')]),
        (svc_ui["services"], [(svc_name(lang, k), svc_path(lang, k)) for k in ORDER]),
        (cd.UI[lang]["work"], [(c[lang]["h1"], work_path(lang, c["slug"])) for c in cd.CASES]),
        (idata.UI[lang]["insights"], [(a[lang]["h1"], ins_path(lang, a["slug"])) for a in idata.ARTICLES]),
    ]


def site_index(lang):
    t = SITE_INDEX[lang]
    url, alt = SITE + base(lang) + 'sitemap/', SITE + base(other(lang)) + 'sitemap/'
    trail = [(cd.UI[lang]['home'], base(lang)), (t['crumb'], base(lang) + 'sitemap/')]
    secs = site_index_sections(lang)
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": plain(t['title']), "description": plain(t['desc']),
         "inLanguage": lang, "isPartOf": {"@id": SITE + "/#website"},
         "hasPart": [{"@type": "WebPage", "name": plain(n), "url": SITE + u} for _, items in secs for n, u in items]},
        crumbs_schema(trail)]}
    lists = '\n'.join(f'      <h2>{h}</h2>\n      <ul>\n' + '\n'.join(f'        <li><a href="{u}">{n}</a></li>' for n, u in items) + '\n      </ul>'
                      for h, items in secs)
    other_lang = 'en' if lang == 'ar' else 'ar'
    body = f'''{hero(lang, trail, t["crumb"], t["h1"], t["intro"])}

<section class="prose-sec site-index" data-theme="light">
  <div class="wrap">
    <div class="prose">
{lists}
      <h2>{t["other"]}</h2>
      <ul>
        <li><a href="{base(other_lang)}sitemap/" hreflang="{other_lang}" lang="{other_lang}">{t["other_t"]}</a></li>
        <li><a href="/sitemap.xml">{t["xml"]}</a></li>
      </ul>
    </div>
  </div>
</section>'''
    warn_len(f'{lang}/sitemap', t['title'], t['desc'])
    return page(lang, t['title'], t['desc'], url, alt, schema, body)


def main():
    for d in ('work', 'ar/work', 'insights', 'ar/insights', 'sitemap', 'ar/sitemap'):
        shutil.rmtree(d, ignore_errors=True)
    n = 0
    for lang in ('en', 'ar'):
        pre = 'ar/' if lang == 'ar' else ''
        jobs = [(f'{pre}work/index.html', work_hub(lang)), (f'{pre}insights/index.html', insights_hub(lang))]
        jobs += [(f'{pre}work/{c["slug"]}/index.html', case_page(lang, c)) for c in cd.CASES]
        jobs += [(f'{pre}insights/{a["slug"]}/index.html', article_page(lang, a)) for a in idata.ARTICLES]
        jobs += [(f'{pre}sitemap/index.html', site_index(lang))]
        for rel, (content, ver) in jobs:
            check(content, rel)
            write(rel, content, ver)
            n += 1
    print(f'content pages: {n} written (case studies, insights and the site index, EN + AR)')


if __name__ == '__main__':
    main()
