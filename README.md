# Clayton Miles Recruitment website

Static GitHub Pages website for Clayton Miles Recruitment.

## Local development

From the repository root, start a local server:

```powershell
python tools/preview.py
```

Then open `http://127.0.0.1:8765/`.

The preview serves both existing clean routes such as `/logistics-transport-recruitment` and their `.html` equivalents at the root. Do not use `python -m http.server` or open the source HTML directly: those methods do not apply the permalink mappings. This preview handles explicit HTML permalinks; it does not run or validate the complete Jekyll build.

## Repository structure

- `index.html` is the homepage; the Google ownership verification HTML also stays at the root.
- `pages/` contains all other website HTML, each mapped to its existing root URL.
- `scripts/` contains shared header, footer, landing-page and vacancies JavaScript.
- `styles/` contains the shared stylesheet.
- `images/` contains referenced visual assets and the local Lucide icon sprite.
- `robots.txt`, `sitemap.xml` and `CNAME` control search crawling and the custom domain.
- `THIRD_PARTY_NOTICES.md` records the Lucide icon licence.
- `docs/seo/` contains keyword research and is excluded from publishing.
- `tools/` contains local development tools and is excluded from publishing.
- `_config.yml` configures GitHub Pages/Jekyll publishing.

## Preserve public URLs

Each HTML file in `pages/` starts with an explicit Jekyll mapping:

```yaml
---
layout: null
permalink: /registered-manager-recruitment.html
---
```

Jekyll removes this metadata and publishes the HTML at its original root path. GitHub Pages continues to resolve existing extensionless routes to those same HTML files. Do not change existing permalinks, put `/pages/` into links, or replace these paths with `/name/index.html`.

Page markup, canonical URLs, sitemap entries, internal links and existing asset paths are preserved. `scripts/`, `styles/` and `images/` retain their existing paths to avoid changing public asset URLs.

Do not add `.nojekyll` or switch to deploying raw source files without a Jekyll build. For a new page, add HTML under `pages/` with its intended `.html` permalink, then update navigation and the sitemap as appropriate. New location pages use a nested permalink such as `/locations/london.html` and a source filename such as `pages/locations-london.html`. Use root-relative links and assets on pages that can be served at nested paths. Clean URLs remain canonical; the `.html` aliases resolve to the same content on GitHub Pages.

## Admin, HR and location SEO pages

The admin hub and its HR, payroll and document controller service pages use the established sector design. The retired `/admin-hr-recruitment` and `/admin-hr-recruitment.html` routes have been removed; their previous content is archived under `docs/seo/migrations/`, which is excluded from publishing.

`tools/build_brief_pages.py` contains the service-page content and builds the four service pages and locations hub. `tools/build_location_pages.py` builds the five city pages. Keep generated HTML and source content aligned when making changes. Hamza confirmed UK-wide permanent recruitment coverage, including all five cities, and requested the full set in this implementation. Every city has a different employer resource and a cited primary transport source; no city-specific office or placement history is claimed. Internal briefs are excluded from the public build.

GitHub Pages does not provide repository-controlled HTTP 301 redirects. The retired admin/HR routes return 404 after deployment; a true HTTP 301 to `/admin-recruitment` would need a hosting or proxy redirect rule. Keep `pages/admin-recruitment.html`: its `.html` permalink also serves the clean `/admin-recruitment` URL, so deleting it would remove the main page. Both variants declare the clean URL as canonical. Search Console query history was not available during this migration.

The contact page's employer brief opens an email or WhatsApp draft for the visitor to review. It does not send or store enquiries on a backend. No analytics has been added.

The admin hub's detailed content and region controls are defined in `tools/admin_page_content.py` and `scripts/admin-coverage.js`. Its UK map reuses the existing public-domain Natural Earth outline from the Registered Manager page, with illustrative service-region highlights. Mouse hover, keyboard focus and touch/click all select a region. The Registered Manager offer and map behaviour are separate.

HR, payroll and document controller pages follow the admin page's section order and components, including the animation and interactive coverage map. Their tailored content lives in `tools/hr_page_content.py` and `tools/specialist_page_content.py`; `tools/build_brief_pages.py` generates the published HTML. Update the source content and regenerate together. Specialist pages use their own hiring scope and timelines rather than copying admin placement claims or testimonials.

All recruitment landing pages include the same static benefits strip immediately after the hero: no upfront fees, nationwide coverage and permanent hires. `tools/recruitment_shared.py` supplies this markup for generated pages, with the shared responsive styles in `styles/styles.css`.

The engineering landing page also uses the admin layout, with its original engineering animation. Its copy, role cards, specialist services and FAQs are defined in `tools/engineering_page_content.py` and generated by `tools/build_brief_pages.py`. All engineering specialisms share one grid linking to their landing pages; BMS links to the building services page's BMS section.

The eleven engineering specialist pages use the same layout, with individually authored copy in `tools/engineering_specialism_editorial.py`. `tools/engineering_specialism_content.py` combines it with stable role IDs, link destinations and assets from `tools/engineering_specialism_structure.json`; editorial paragraphs are not generated from sentence templates. The user's keyword lists, in priority order, remain in `tools/engineering_specialism_keywords.json`. Rebuild with `python tools/build_brief_pages.py`, then run `python tools/audit_engineering_content.py` to check keyword coverage, duplication and interface preservation against the pre-rewrite snapshot. The page-by-page editorial review and technical sources are recorded in `docs/seo/engineering-specialists-editorial-audit.md`. Specialist enquiries keep `sector=engineering` and include a `specialism` parameter. Each new page belongs in `sitemap.xml` with its clean canonical URL.

## Deployment

The `main` branch root deploys through the existing GitHub Pages Jekyll build to `https://claytonmiles.co.uk/`. No redirects or domain changes are required for this source reorganisation. Confirm the Pages build succeeds after publishing.

Before pushing, check JavaScript syntax and whitespace:

```powershell
node --check scripts/site-header.js
node --check scripts/site-footer.js
node --check scripts/landing-pages.js
node --check scripts/vacancies.js
git diff --check
```
