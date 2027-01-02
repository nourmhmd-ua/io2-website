# io2 — premium website

Static site. Live at https://io2.agency (GitHub Pages, repo nourmhmd-ua/io2-website, branch main).

## Editing workflow
1. Edit the **sources**: `index.html` (English), `styles.css`, `rtl.css`, `main.js`, and the shared section data in `tools/services_data.py` / `tools/consult_data.py`. Arabic copy lives in `tools/build_ar.py`.
2. Run `sh tools/build.sh`. It minifies CSS/JS (self-hosted fonts bundled in), stamps a cache-busting version, regenerates `ar/index.html` and `sitemap.xml`. Needs Node (for `npx esbuild`) and Python 3.
3. Never hand-edit `*.min.css`, `*.min.js`, `ar/index.html`, `services/`, `ar/services/`, `design/`, `work/`, `insights/`, `sitemap/` (and their `ar/` copies) or `sitemap.xml` (they are generated).
4. Commit and push to `main`; GitHub Pages publishes in ~30 seconds.

Preview locally:

```
python3 -m http.server 5178
```

## Files
- `index.html` — English page: content, SEO meta, schema (MarketingAgency + FAQ), hreflang
- `ar/index.html` — Arabic (RTL) page, Tajawal font, Arabic SEO title/description/schema; `rtl.css` mirrors the layout
- `styles.css` — brand tokens (Indigo #5E2DF7, Golden Yellow #FFE000, Electric Navy, Spring Green, Tomato), Inter
- `main.js` — GSAP 3.13 + ScrollTrigger (self-hosted in assets/vendor, bundled to assets/build/vendor.min.js), native scrolling; own lightweight headline splitter, hero "input → system → output ×2" canvas
- `assets/fonts/` — self-hosted Inter, JetBrains Mono and Tajawal (Latin + Arabic subsets); no Google Fonts requests
- `llms.txt` — summary for AI search engines (ChatGPT, Claude, Perplexity)
- `tools/` — build scripts (see Editing workflow)
- `assets/` — web exports of the **original** logo files in `IO2/logo-02/` (trimmed and resized only; the artwork isn't changed)
- `assets/video/` — cinematic background loops generated with Higgsfield (Seedance 2.0): 720p H.264 for desktop/iPad, `-sm` 480p for phones, `.webp` poster; full-quality originals in ../video-masters/. Played at low opacity, lazy-loaded, paused off-screen, poster-only with reduced motion or Data Saver
- `assets/img/` — photos as responsive WebP (720 / 1440 px). The Kuwait Towers, Muscat corniche, Dubai, Doha and Manama photos have 480 / 720 / 1080 px steps (the `-1440` file is 1080 px wide, 840 px for Kuwait; all under 80 KB). The content production studio photo has the same steps (its `-1440` file is 960 px wide) but no page uses it yet. People & workplace scenes generated with Magnific; GCC city skylines, Muscat corniche and the analytics screen are from Unsplash (free licence, commercial use allowed)
- **Image size:** photos, video posters and client logos stay under 80 KB. `tools/image_budget.py` picks the width and quality. Design gallery images are 720 to 1400 px wide and have `-480` and `-720` copies for phones (covers: `-480` only), offered through `srcset`; the design image and work video scripts use it, and `python3 tools/image_budget.py <file.webp>` shrinks a file by hand. The design gallery shows every slide at the same size whatever its width.
- **Image versions:** `tools/version_images.py` (run by the build) adds `?v=<content hash>` to every image URL in the pages, the CSS and the sitemap, because images are cached for 31 days. Replace a file under the same name, run the build, and only that image gets a new URL. Write image paths without `?v=` in the templates. Site icons, `og-image.png` and videos are not stamped.
- `robots.txt`, `sitemap.xml` (with image entries), `site.webmanifest` — SEO + add-to-home-screen on iPhone/iPad

## Free consultation → Calendly
Booking uses https://calendly.com/io2agency/30min, set once per page in
`<meta name="io2:calendly" content="...">` (index.html and ar/index.html).
- The consultation card is a branded booking card (experts, 3 steps, next 6 days, weekends included). Picking a day opens the Calendly popup on that date; "See all available times" and every "Free consultation" button open it too. Calendly's script is pre-loaded when the card is near so the popup opens instantly.
- Bookings are tagged utm_source=website, utm_medium=cta, utm_campaign=free-consultation, utm_content=nav|mobile-menu|day-picker|booking-card (+ -en/-ar) — visible in Calendly's booking details.
- On booking, a confirmation shows and a `consultation_booked` event is sent to GA4.
- Empty the meta content to fall back to the WhatsApp booking form.
- Brand colours in the widget need a paid Calendly plan; on the free plan Calendly shows its default colours.

## Service pages
9 services, each with an English and an Arabic page, plus a hub: `/services/`, `/services/<slug>/`, `/ar/services/`, `/ar/services/<slug>/` (slugs in `tools/services_data.py` → `SLUGS`).
- Copy lives in `tools/service_pages_data.py` (intro, what's included, who it's for, FAQ, related services). Edit there, then run the build.
- `tools/build_services.py` generates the pages and copies the nav, mobile menu and footer from the built home pages, so they stay in sync.
- Each page has Service + BreadcrumbList + FAQPage schema, hreflang pairs and is listed in `sitemap.xml`.
- The hub (`/services/`) has its own FAQ (cost, timelines, languages, contract terms, AI agents) with FAQPage schema: `UI[lang]["hub_faq"]` in `tools/service_pages_data.py`.
- Each service page lists the case studies made with that service ("Related case studies": every case whose `services` includes it; today social media and content production).
- **Cards:** on every case study and article card the title is the link, so the anchor text names the page; CSS stretches it over the whole card (`case_card()` / `article_card()` in `tools/home_content.py`).
- Each service page lists its matching insights ("Related insights"): every article whose `services` includes that service, plus articles marked `all_services`.
- Script: `page.js` (no GSAP): nav, menu, dark/light mode, Calendly popup (utm_content `service-<key>-hero|cta`), scroll reveal, GA4 `consultation_booked` and `whatsapp_click` with `service_page`.
- The home page service cards and footer link to these pages; `404.html` sends old service URLs to the matching page.

## Case studies, results and reviews (/work/)
`tools/build_content.py` builds `/work/` (selected work + the combined campaign results from `tools/results_data.py`) and one page per case study, EN + AR, with Article, VideoObject and BreadcrumbList schema.
- Case copy lives in `tools/cases_data.py`. `published` / `updated` per case are shown on the page and used in the Article schema; bump `updated` when a case's copy changes. The `/work/` hub FAQ is `UI[lang]["hub_faq"]` in the same file. Each case only states what is visible in its video or already on the site. Add `brief`, `results` (with `source`) and `quote` when io2 has real, approved material; each section appears only when its field is filled. A quote is also published as a schema.org Review.
- `business` ("What this means for your business") and `faq` (with FAQPage schema, plus the shared `faq_common`) only restate what the case page already says.
- Every case page also carries io2's combined totals that apply to social video (`CASE_PAGE_STATS` in `tools/results_data.py`), with the hub's lead and source note, and a line saying they are agency totals and not that case's results. "Related case studies" links each case to all the others.
- Hub dates: `HUB_DATES` in `tools/cases_data.py` (/work/) and `tools/insights_data.py` (/insights/). "Last updated" moves forward by itself when a case or article has a newer `updated`; bump it by hand only when the hub's own copy changes.
- Client reviews: `tools/reviews_data.py`. Empty = no reviews section and no rating markup. Add only real reviews you have permission to publish; the hub then shows them with Review + AggregateRating schema.
- Homepage "Work" reel links to `/work/`; the footer "Explore" column links to case studies, insights, design and the site index.

## Insights blog (/insights/)
Bilingual articles in `tools/insights_data.py` (one entry = an English and an Arabic page at the same slug, hreflang-paired). Each has an "In short" answer box, sections, an FAQ (FAQPage schema), BlogPosting schema and related-service links.
- Set `AUTHOR` to a real team member to show a named author with Person schema (until then articles are credited to the io2 team).
- No made-up prices or statistics: figures about io2's own campaigns come from `tools/results_data.py`.
- New articles are added to the sitemap, the hub and the matching service pages automatically; also add them to `llms.txt` (English and Arabic URL).
- Every article shows "Published" and "Last updated": bump `updated` whenever its copy changes.

## Discovery: navigation, home sections, site index
- **Primary navigation** (`index.html`, copied to every page by the build): Services, Work, Insights, Design, then the in-page anchors. Links with `class="nav__opt"` (System, Process, Markets) are hidden between 901 and 1279 px so the bar stays on one line; they stay in the mobile menu. Arabic labels are in `tools/build_ar.py`.
- **Home "Selected work" and "Latest insights"**: generated by `tools/home_content.py` from `tools/cases_data.py` (all case studies) and `tools/insights_data.py` (the newest three articles), EN in `tools/build.sh`, AR in `tools/build_ar.py`. They reuse each case's poster, tag and name and each article's kicker, title and description, with the same card markup as `/work/` and `/insights/`.
- **Site index** `/sitemap/` and `/ar/sitemap/` (built by `tools/build_content.py`): every page, grouped by section, linked from the footer "Explore" column. New pages appear there automatically.
- **Hub FAQs**: `/services/` (`tools/service_pages_data.py`), `/work/` (`tools/cases_data.py`), `/insights/` (`UI[lang]["hub_faq"]` in `tools/insights_data.py`) and `/design/` (`PAGE[lang]["faq"]` in `tools/design_data.py`), each with FAQPage schema. Answers only restate copy already on the site.
- **Service page dates**: `DATES` in `tools/service_pages_data.py` is shown as "Published / Last updated" on each service page (same line as the case studies and articles) and used as the page's datePublished / dateModified. Bump a service's `updated` when its visible copy changes.

## Listings and reviews
`marketing/listings-kit.md`: profile copy (EN + AR), the list of directories, a roundup pitch and review-request messages. Note: GitHub Pages also serves this file publicly.

## Email address and Cloudflare
Cloudflare's Email Address Obfuscation rewrites every visible email into a `/cdn-cgi/l/email-protection` link, which is a 404 for crawlers and hides the address from them. The `<!--email_off-->` ... `<!--/email_off-->` comments around each page's body (`index.html`, `404.html`, `tools/build_services.py`) turn that off. Keep them, and don't minify them away.

## www redirect (one hop)
`http://www.io2.agency` currently takes two hops (http://www → https://www → https://io2.agency). This is set in the DNS/CDN (Cloudflare), not in this repo. In Cloudflare → Rules → Redirect Rules, add a Single Redirect: *When hostname equals `www.io2.agency`* → *Dynamic* `concat("https://io2.agency", http.request.uri.path)`, status 301, preserve query string. If "Always Use HTTPS" still fires first for `http://www`, turn it off and add a second rule for `http://io2.agency` → `https://io2.agency` (same expression). Check with `curl -sIL http://www.io2.agency/`: there should be one 301, then 200.

## Clients and work sections
- **Clients:** logo files in `../io2 portfolio/logos` → `python3 tools/clients_logos.py` (removes the background, upscales, white marks in `assets/clients/`). Names and order: `tools/clients_data.py`.
- **Work:** vertical videos in `../io2 portfolio/videos` → `FF=<ffmpeg> sh tools/work_videos.sh` (720p video with sound, 6 s silent preview, poster, in `assets/work/`). Titles and tags: `tools/work_data.py`. Previews play only while on screen (not with reduced motion or Data Saver); tapping opens the player and sends a GA4 `video_play` event.
- Then run `sh tools/build.sh`.

## Google Analytics 4
GA4 property "io2", web stream io2.agency, Measurement ID `G-9J465CT9MQ`. The gtag snippet sits in the `<head>` of `index.html` (copied into `ar/index.html` by the build, and into every generated page) and `404.html`. It loads gtag.js only when the host is io2.agency (or a subdomain), so local previews (`127.0.0.1`), Playwright checks and other hosts send nothing. `gtag()` and `dataLayer` still exist everywhere, so `trackEvent()` calls are harmless off-site.
Enhanced measurement covers page views, scrolls, outbound clicks (incl. wa.me), etc. Custom events from `main.js` (`trackEvent()`):
- `generate_lead` (`lead_source`: contact_form | consultation_form, `lead_goal`) when a WhatsApp form is submitted
- `consultation_booked` (`lead_source`: calendly) when a Calendly meeting is booked
All carry `page_language` (en/ar). Mark `generate_lead` and `consultation_booked` as key events in GA4 Admin.

## IndexNow (Bing & co.)
Key file: `8c0d80d7eba8e765368704bbecff347c.txt` in the site root (keep it). `.github/workflows/indexnow.yml` submits every URL in `sitemap.xml` to IndexNow ~90 s after each push to `main` (also runnable by hand from the Actions tab). Bing Webmaster Tools → IndexNow shows what was received.

## Dark / light mode
Toggle in the nav (sun/moon). Choice is remembered per visitor; default is dark.

## Before going live
- Social links: Instagram @io2.agency, LinkedIn /company/io2agency, Facebook /io2agency, WhatsApp wa.me/96877220770 (footer, contact section, schema sameAs, llms.txt).
- Live on https://io2.agency (GitHub Pages custom domain via the CNAME file; DNS at Hostinger). Submit https://io2.agency/sitemap.xml in Google Search Console.
- Create / verify the Google Business Profile for io2 in Muscat (biggest lever for local "marketing agency Muscat" searches).
- Add client logos and real case-study numbers when you have them. The site doesn't include any made-up metrics.

## 404 page
`404.html` is a branded, noindex "page has moved" page (English, or Arabic under /ar/) for old WordPress URLs.
