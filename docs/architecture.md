# Site structure

This is a multi-page static website built with Python's standard library. The source of truth is `src/content.json`; `scripts/build.py` renders HTML pages and copies local assets into `dist/`.

## Routes

- `/` — personal brand homepage
- `/services/` — overview of practice areas
- `/services/marriage-family/` — marriage and family matters
- `/services/inheritance/` — inheritance disputes
- `/services/family-property-partition/` — family property partition and co-owned property disputes
- `/cases/` — reserved for verified, publishable case records
- `/articles/` — reserved for lawyer-reviewed practical Q&A
- `/about/` — lawyer profile
- `/contact/` — official firm contact route and privacy notice

## Content safeguards

The site only uses the known name, firm, city, and practice areas. It does not invent credentials, years of practice, matter counts, outcomes, testimonials, or personal contact details. Case entries are intentionally absent until verified and cleared for publication. The website does not collect case materials or personal information.

## SEO and GEO foundation

Each page has a distinct title and description, canonical URL, indexable metadata, responsive layout, and semantic headings. The build creates a sitemap and `robots.txt`; the homepage and lawyer profile include Person/LegalService JSON-LD using only confirmed facts.

## Build

Run `python3 scripts/build.py`. Deploy the generated `dist/` directory as a static site. The requested apex domain is recorded in `dist/CNAME`; the hosting provider's own DNS records still need to be configured at the registrar.
