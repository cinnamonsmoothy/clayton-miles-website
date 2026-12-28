# December 2026 page-brief implementation

The four service briefs were implemented as an admin recruitment hub and separate HR, payroll and document controller service pages. All pages use crawlable HTML, the existing sector design, visible breadcrumbs, Service/BreadcrumbList data, clean canonicals and employer CTAs. The admin hub links its three specialists, and the existing engineering, healthcare and social-care pages have contextual links back to the appropriate service.

Hamza confirmed UK-wide service coverage and requested London, Manchester, Birmingham, Leeds and Edinburgh pages. The final city pages cover all recruitment specialisms and both permanent and temporary enquiries. Each has local area coverage, nine employer FAQs, the homepage sector-icon and service-route components, and the admin-style recruitment timeline. Tables and transport-planning sections were removed at the user's request.

Each city has a local interactive vector map. London includes 32 boroughs and the City of London; Greater Manchester includes ten boroughs; Birmingham, Leeds and Edinburgh use generalised local areas. See [city map sources](city-map-sources.md) for licensing and boundary-vintage limitations. The main locations page retains the UK map. No city-specific branches, clients, salary ranges or placement history are claimed.

The old `/admin-hr-recruitment.html` and its clean alias have been removed and return 404 after deployment. Their useful office, medical and HR scope is preserved across the new hub and specialist pages; the full previous page is archived in `migrations/admin-hr-previous.html`, excluded from publishing. Search Console history was unavailable, so historic query ownership remains unverified. GitHub Pages cannot implement a repository-defined HTTP 301; a hosting or proxy change would be needed to redirect these retired URLs. The `/admin-recruitment.html` permalink remains necessary to serve the clean `/admin-recruitment` URL; both variants declare the clean URL as canonical.

The existing email, WhatsApp and phone contact options remain. The added employer intake fields prefill specialism and city from service CTAs, and prepare an email or WhatsApp draft. Visitors review and send it in their app. Nothing is stored or sent automatically by the website. Analytics remains excluded as requested.

Internal source PDFs, the migration archive, build tools and QA captures are excluded from the GitHub Pages output. New city pages use `/locations/city.html` publishing mappings, clean `/locations/city` canonicals and root-relative assets. The sitemap lists canonical URLs only.

## Validation

The admin hub was subsequently refined to the supplied section-by-section design: its original four-line rotating hero, progressively grey text and Lottie introduction are retained; the body now includes eight function cards containing 32 roles, three illustrated specialist links, an employer comparison, twelve industry icons, a process styled like the Registered Manager timeline, ten interactive UK coverage regions and eight employer FAQs. All requested keyword phrases appear in contextual copy. The map uses the existing public-domain UK outline; its service-region bands are labelled illustrative rather than administrative boundaries. No speculative city pages were added for the regional coverage entries.

Admin-page checks covered all card counts and role lists, specialist destinations, local fragment links, all ten map highlights by hover, keyboard focus and click, FAQ expansion and 320/390/768px layouts without document overflow. Both the existing hero and Lottie remain functional. These updates remain local pending deployment.

Validated 26 HTML pages and 79 unique internal pages/assets, including all sitemap targets, with no broken destinations. The ten new pages passed single-H1, unique metadata, canonical, structured-data and employer-CTA checks. Responsive checks covered 320, 390, 768 and 1440px widths with no horizontal document overflow. Nested city navigation and logo loading, mobile menu opening, legacy admin query/fragment preservation, location/specialism prefilling and both app-draft handoffs were checked in Chromium. No enquiry was sent. JavaScript syntax, Python compilation and Git whitespace checks passed. A full Jekyll build and production deployment have not been run for this change.

## Final interface refinements, 27 December 2026

Desktop navigation centres Hire Staff, Find Work and Contact, with WhatsApp on the right. Hire Staff opens Sectors, Permanent staffing and Temporary staffing; Sectors opens an adjacent flyout, with inline Admin and Children?s Care subpages. Mobile retains its expandable navigation. Find Work has only View vacancies and Send your CV. Individual cities appear in the shared footer. A desktop dark-glass WhatsApp/email panel appears when scrolling down and hides on upward scrolling.

The repeated admin overview was removed. The existing homepage Medical Receptionist testimonial and three company statistics appear together further down the admin page. Source claims and endorsement approval should remain supported by business records. Sitemap validation covers all 22 indexable canonical pages; recently changed content pages carry modification dates. QA screenshots and large original geographic datasets are ignored by Git and excluded from publishing.
