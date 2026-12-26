"""Results section (EN + AR): combined campaign numbers with no client names.
Source: Meta lifetime per account (Meta Ads MCP, 11 accounts, Dec 2026; RWC 2024 full lifetime from Ads Manager via Cowork, results-lifetime-dec.csv),
Google Ads / TikTok / Snapchat from results-lifetime.csv (to Oct 2026) plus November 2026 from Pipeboard
(TikTok Royal World Automobile_adv November not included: not in Pipeboard access). GA4 from results-lifetime.csv. Video plays = Meta video plays + TikTok plays + YouTube and Snapchat views.
Every figure is rounded down. Reach is summed per account, so one person reached by two clients counts twice.
Highlights name the sector only, never the client, the account or the country."""

AS_OF = {"en": "December 2026", "ar": "ديسمبر 2026"}

# (prefix, number, decimals, suffix, EN label, AR label)
STATS = [
    ("$", 427, 0, "K+", "Ad spend managed across Meta, Google, TikTok and Snapchat", "ميزانية إعلانات أدرناها على Meta وGoogle وTikTok وSnapchat"),
    ("", 486, 0, "M+", "Ad impressions", "ظهور إعلاني"),
    ("", 215, 0, "M+", "Video plays", "تشغيل فيديو"),
    ("", 8.1, 1, "M+", "Clicks and swipes to websites, stores and chats", "نقرة وسحبة إلى المواقع والمتاجر والمحادثات"),
    ("", 34, 0, "M+", "Post engagements on Meta", "تفاعل مع المنشورات على Meta"),
    ("", 20, 0, "M+", "People reached on Meta, combined across accounts", "شخص وصلنا إليهم على Meta عبر الحسابات مجتمعة"),
    ("", 105, 0, "K+", "WhatsApp and Messenger conversations started", "محادثة بدأت على واتساب وماسنجر"),
    ("", 4, 0, "M+", "Users across a marketplace website and app we market", "مستخدم لمنصة سوق إلكتروني (موقع وتطبيق) نسوّق لها"),
]

# (EN sector, AR sector, big figure, EN detail, AR detail)
CASES = [
    ("Automotive", "السيارات", "7,238",
     "WhatsApp conversations from one vehicle-arrival campaign, at $1.72 each.",
     "محادثة واتساب من حملة واحدة لوصول سيارات، بتكلفة 1.72$ للمحادثة."),
    ("Retail", "التجزئة", "$0.61",
     "Cost per WhatsApp conversation across 3,766 chats for a toy retailer.",
     "تكلفة المحادثة على واتساب عبر 3,766 محادثة لمتجر ألعاب."),
    ("E-commerce", "التجارة الإلكترونية", "$76K",
     "In website sales tracked from Meta ads, across 1,292 purchases.",
     "مبيعات على الموقع تتبعناها من إعلانات Meta، عبر 1,292 عملية شراء."),
    ("Marketplace", "المنصات", "$0.03",
     "Cost per link click across 224,235 clicks, with a 3.30% click-through rate.",
     "تكلفة النقرة عبر 224,235 نقرة، ونسبة نقر 3.30%."),
    ("Awareness", "الوعي بالعلامة", "1.69M",
     "People reached by one awareness campaign at $0.17 per 1,000 impressions.",
     "شخص وصلت إليهم حملة وعي واحدة بتكلفة 0.17$ لكل 1,000 ظهور."),
    ("Automotive", "السيارات", "$0.02",
     "Cost per swipe on Snapchat across 118,944 swipes in one shipping-update campaign.",
     "تكلفة السحبة على Snapchat عبر 118,944 سحبة في حملة واحدة لتحديثات الشحن."),
]

EN = {"lang": "en", "eyebrow": "Results", "h2a": "Real campaigns.", "h2b": "Real numbers.",
      "lead": "Combined results from the campaigns io2 plans and runs for clients across the GCC. Client names and account details stay private.",
      "label": "Campaign results", "cases": "Campaign highlights",
      "note": "Source: Meta, Google Ads, TikTok and Snapchat ad managers plus Google Analytics 4. Lifetime totals for every client account we run, to {d}. Meta keeps 37 months of data. Figures rounded down. Reach is summed per account."}
AR = {"lang": "ar", "eyebrow": "النتائج", "h2a": "حملات حقيقية.", "h2b": "أرقام حقيقية.",
      "lead": "نتائج مجمّعة من الحملات التي تخطط لها io2 وتديرها لعملائها في الخليج. أسماء العملاء وتفاصيل الحسابات تبقى خاصة.",
      "label": "نتائج الحملات", "cases": "أبرز الحملات",
      "note": "المصدر: مديرو إعلانات Meta وGoogle Ads وTikTok وSnapchat وGoogle Analytics 4. إجماليات كاملة لكل حسابات العملاء التي ندير حتى {d}. تحتفظ Meta ببيانات 37 شهرًا. الأرقام مقرّبة للأسفل، والوصول مجموع لكل حساب."}


def stat(s, ar):
    pre, num, dec, suf, en, a = s
    return f'<div class="stat"><b dir="ltr">{pre}<span class="counter" data-to="{num}" data-dec="{dec}">{num:.{dec}f}</span>{suf}</b><span>{a if ar else en}</span></div>'


def render(d, prefix="assets/", cases_block=True):
    """cases_block=False leaves out the "Campaign highlights" list (the /work/ hub shows it as its own block, see render_industry)."""
    ar = d["lang"] == "ar"
    stats = [stat(s, ar) for s in STATS]
    cases = []
    for se, sa, big, en, a in CASES:
        cases.append(f'<li class="results__case"><span class="results__tag mono">{sa if ar else se}</span><b dir="ltr">{big}</b><p>{a if ar else en}</p></li>')
    highlights = f'''    <h3 class="results__sub mono">{d["cases"]}</h3>
    <ul class="results__cases">
      {"".join(cases)}
    </ul>''' if cases_block else ''
    return f'''<section class="results" id="results" data-theme="dark" aria-label="{d["label"]}">
  <div class="wrap">
    <div class="results__head">
      <p class="eyebrow mono"><span class="idx">●</span> {d["eyebrow"]}</p>
      <h2 class="h2"><span class="split">{d["h2a"]}</span><br><span class="slash" aria-hidden="true"></span><span class="split">{d["h2b"]}</span></h2>
      <p class="lead">{d["lead"]}</p>
    </div>
    <div class="stats results__stats">
      {"".join(stats)}
    </div>
{highlights}
    <p class="results__note">{d["note"].format(d=AS_OF[d["lang"]])}</p>
  </div>
</section>'''


# "Ad results by industry" block on the /work/ hub: the same CASES figures as the homepage, copied as they are.
# Industry labels only: never client names, and never linked to a case study.
INDUSTRY = {
    "en": {"h2": "Ad results by industry", "label": "Ad results by industry",
           "lead": "Single campaigns from the ad accounts io2 runs, grouped by industry. Client names and account details stay private.",
           "note": "Source: the Meta, Google Ads, TikTok and Snapchat ad managers, lifetime figures to {d}. These are the same campaign highlights shown on our homepage. Results vary by industry, offer and audience."},
    "ar": {"h2": "نتائج الإعلانات حسب القطاع", "label": "نتائج الإعلانات حسب القطاع",
           "lead": "حملات منفردة من حسابات الإعلانات التي تديرها io2، مصنّفة حسب القطاع. أسماء العملاء وتفاصيل الحسابات تبقى خاصة.",
           "note": "المصدر: مديرو إعلانات Meta وGoogle Ads وTikTok وSnapchat، أرقام كاملة حتى {d}. هذه أبرز الحملات نفسها المعروضة في صفحتنا الرئيسية. تختلف النتائج حسب القطاع والعرض والجمهور."},
}


def render_industry(lang):
    ar = lang == "ar"
    t = INDUSTRY[lang]
    items = "".join(f'<li class="results__case"><span class="results__tag mono">{sa if ar else se}</span><b dir="ltr">{big}</b><p>{a if ar else en}</p></li>'
                    for se, sa, big, en, a in CASES)
    return f'''<section class="results results--industry" id="industry-results" data-theme="dark" aria-label="{t["label"]}">
  <div class="wrap">
    <div class="results__head">
      <h2 class="h2">{t["h2"]}</h2>
      <p class="lead">{t["lead"]}</p>
    </div>
    <ul class="results__cases">
      {items}
    </ul>
    <p class="results__note">{t["note"].format(d=AS_OF[lang])}</p>
  </div>
</section>'''



# Combined totals on each case-study page: only the STATS that apply to social video (by EN label), with the lead and
# source note of the /work/ hub word for word. "scope" says they are agency totals, not results of that case.
CASE_PAGE_STATS = ("Ad impressions", "Video plays", "Post engagements on Meta", "People reached on Meta, combined across accounts")


def render_combined(lang, h2, scope):
    d = AR if lang == "ar" else EN
    picked = [s for s in STATS if s[4] in CASE_PAGE_STATS]
    assert len(picked) == len(CASE_PAGE_STATS), "CASE_PAGE_STATS labels must match STATS"
    return f'''<section class="results results--combined" id="combined-results" data-theme="dark" aria-label="{h2}">
  <div class="wrap">
    <div class="results__head">
      <h2 class="h2">{h2}</h2>
      <p class="lead">{d["lead"]}</p>
      <p class="results__scope">{scope}</p>
    </div>
    <div class="stats results__stats">
      {"".join(stat(s, lang == "ar") for s in picked)}
    </div>
    <p class="results__note">{d["note"].format(d=AS_OF[lang])}</p>
  </div>
</section>'''
