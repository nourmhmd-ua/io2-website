"""Client reviews shown on /work/ and /ar/work/ (built by tools/build_content.py).

Leave REVIEWS empty until you have real reviews. When it has entries, the case-studies hub shows a
"What clients say" section and adds schema.org Review + AggregateRating markup for io2 Agency.

Only add reviews that:
  - were written by a real client (named person and company), and
  - you have permission to publish, word for word (you may add a translation in the other language).
Never write or edit a review yourself, and never add ratings that were not given.
Tip: collect them on Google Business Profile, Clutch or Sortlist first (see marketing/listings-kit.md), then copy them here
with the source, so the same review can be checked on a third-party site.

Format: {"name": "Full name", "company": "Company", "role_en": "...", "role_ar": "...", "rating": 5,
         "en": "Review text in English", "ar": "نص المراجعة بالعربية", "date": "2026-12-01", "source": "Google"}
"""

REVIEWS = []
