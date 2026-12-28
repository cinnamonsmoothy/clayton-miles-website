"""Build the static service pages specified in the December 2026 SEO briefs.

Uses the existing sector components. Location coverage was confirmed by Hamza.
"""
from pathlib import Path
from html import escape, unescape
import json
from recruitment_shared import recruitment_trust_strip, FINAL_CTAS

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://claytonmiles.co.uk'


def link(path, label):
    return f'<a href="/{path}">{label}</a>'


def section(label, title, body, muted=False, identifier=''):
    eyebrow = f'<span class="section-pill">{label}</span>' if label else ''
    return f'''<section class="home-section {'hgv-services' if muted else ''}"{f' id="{identifier}"' if identifier else ''}>
        <div class="home-container"><div class="section-heading">{eyebrow}<h2>{title}</h2></div>{body}</div>
    </section>'''


def cards(items):
    return '<div class="hgv-card-grid seo-card-grid">' + ''.join(
        f'<article class="hgv-info-card"><h3>{title}</h3><p>{copy}</p></article>' for title, copy in items
    ) + '</div>'


def matrix(caption, columns, rows):
    return '<div class="seo-table-scroll" role="region" aria-label="' + escape(caption) + '" tabindex="0"><table class="seo-matrix"><caption>' + caption + '</caption><thead><tr>' + ''.join(f'<th scope="col">{c}</th>' for c in columns) + '</tr></thead><tbody>' + ''.join('<tr><th scope="row">' + row[0] + '</th>' + ''.join(f'<td>{c}</td>' for c in row[1:]) + '</tr>' for row in rows) + '</tbody></table></div>'


def checklist(items):
    return '<ul class="seo-checklist">' + ''.join(f'<li>{item}</li>' for item in items) + '</ul>'


def faq(items):
    return '<div class="seo-faq faq-list">' + ''.join(f'<details><summary>{q}<span></span></summary><p>{a}</p></details>' for q, a in items) + '</div>'


def process(specialism):
    return section('A focused search', 'How we recruit for your vacancy', cards([
        ('01 / Define the role', f'We discuss your {specialism} vacancy, responsibilities, working arrangements, salary, reporting line and hiring timeframe. The brief separates essential experience from skills that can be developed.'),
        ('02 / Assess the fit', 'We search for relevant professionals and discuss their experience, motivation, availability and expectations. Role-specific systems, qualifications and practical requirements are assessed against your brief.'),
        ('03 / Make the introduction', 'You receive a focused shortlist to review and interview. We coordinate feedback and offer discussions, confirming notice periods and start-date expectations before an appointment is agreed.')
    ]))


def coverage():
    cities = ', '.join(link('locations/' + city.lower(), city) for city in ['London', 'Manchester', 'Birmingham', 'Leeds', 'Edinburgh'])
    return section('UK coverage', 'Recruit around the role, wherever your team works', '<p class="seo-section-copy">We support permanent recruitment across the UK. Tell us the actual work location, any travel between sites, office attendance and interview arrangements so the search reflects how your team operates. Remote recruitment describes how we work with you; it does not mean every vacancy is remote.</p><p class="seo-section-copy">Explore guidance for employers hiring in ' + cities + ', or visit our ' + link('locations', 'UK recruitment coverage hub') + ' for a wider search.</p>', True)


def page(slug, title, h1, description, intro, body, faqs, cta, parent=None, draft=False, city=None, specialism=None):
    admin = slug == 'admin-recruitment'
    hr = slug == 'hr-recruitment'
    payroll = slug == 'payroll-recruitment'
    document_control = slug == 'document-controller-recruitment'
    engineering = slug == 'engineering-recruitment'
    admin_layout = admin or hr or payroll or document_control or engineering or specialism is not None
    body_class = ('home-page sector-landing-page hgv-page logistics-page seo-admin-page'
                  if admin_layout else 'home-page hgv-page logistics-page seo-service-page')
    if specialism is not None:
        body_class += ' engineering-specialism-page'
    hero_heading = ('''<h1 id="page-title" class="fitted-sector-heading"><span class="logistics-hero-line logistics-hero-line-one">Specialist Admin</span><span class="logistics-hero-line logistics-hero-line-two">Recruitment Agency</span><span class="logistics-hero-line logistics-hero-line-three">Finding you</span><span class="logistics-hero-line logistics-hero-line-four"><span class="logistics-dynamic-role" data-rotating-roles="Administrators|Office Managers|Executive Assistants|Receptionists">Administrators</span></span></h1>'''
                    if admin_layout else f'<h1 id="page-title">{h1}</h1>')
    hero_pill = '' if admin_layout else f'<span class="section-pill">{"UK coverage" if slug == "locations" else "Permanent &amp; temporary recruitment" if city else "Permanent recruitment"}</span>'
    animation_scripts = ('''<script src="/scripts/vendor/lottie_svg.min.js" defer></script>
    <script src="/images/lottie/admin-hr.js" defer></script>
    <script src="/scripts/mobile-map-picker.js" defer></script>
    <script src="/scripts/admin-coverage.js" defer></script>
    <script src="/scripts/sector-pages.js" defer></script>''' if admin_layout else '')
    cta_icon = ('<span class="cta-bolt" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m13 2-8 12h6l-1 8 8-12h-6z"/></svg></span>' if admin_layout else '')
    trust_strip = recruitment_trust_strip() if admin_layout else ''
    if hr:
        hero_heading = hero_heading.replace('Specialist Admin', 'Specialist HR').replace('Administrators|Office Managers|Executive Assistants|Receptionists', 'HR Administrators|HR Advisors|HR Managers|HR Business Partners').replace('>Administrators<', '>HR Professionals<')
    if payroll or document_control:
        heading = 'Specialist Payroll' if payroll else 'Document Controller'
        rotating = ('Payroll Administrators|Payroll Specialists|Payroll Managers|Payroll Officers' if payroll
                    else 'Document Controllers|Senior Controllers|Lead Controllers|Document Control Managers')
        initial = 'Payroll Professionals' if payroll else 'Document Controllers'
        hero_heading = hero_heading.replace('Specialist Admin', heading).replace('Administrators|Office Managers|Executive Assistants|Receptionists', rotating).replace('>Administrators<', f'>{initial}<')
    if engineering or specialism is not None:
        hero_heading = hero_heading.replace('Specialist Admin', 'Specialist Engineering').replace('Administrators|Office Managers|Executive Assistants|Receptionists', 'Mechanical Engineers|Electrical Engineers|Maintenance Engineers|CNC Specialists').replace('>Administrators<', '>Engineers<')
        animation_scripts = animation_scripts.replace('/images/lottie/admin-hr.js', '/images/lottie/engineering.js')
    if specialism is not None:
        rotating_roles = specialism.get('rotating_roles', [specialism['people']])
        hero_heading = hero_heading.replace('Specialist Engineering', specialism['hero_line']).replace('Mechanical Engineers|Electrical Engineers|Maintenance Engineers|CNC Specialists', escape('|'.join(rotating_roles), quote=True)).replace('>Engineers<', '>' + escape(rotating_roles[0]) + '<')
    crumbs = [('Home', '/')]
    if parent:
        crumbs.append(parent)
    label = city or unescape(h1).replace('Specialist ', '').replace(' Agency', '')
    crumbs.append((label, '/' + slug))
    crumb_html = '<span aria-hidden="true">/</span>'.join(
        f'<a href="{path}">{name}</a>' if i < len(crumbs)-1 else f'<span aria-current="page">{name}</span>'
        for i, (name, path) in enumerate(crumbs)
    )
    contact = '/contact.html?type=hire'
    if slug != 'locations':
        contact += '&amp;sector=' + ('general' if city else slug.split('/')[-1].replace('-recruitment', ''))
    if specialism is not None:
        contact = '/contact.html?type=hire&amp;sector=engineering&amp;specialism=' + slug.removesuffix('-recruitment')
    if city:
        contact += '&amp;location=' + city
    schema = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', 'name': unescape(h1), 'serviceType': ['Permanent recruitment', 'Temporary staffing'] if city else 'Permanent recruitment', 'url': BASE+'/'+slug,
         'provider': {'@type': 'EmploymentAgency', '@id': BASE+'/#organization', 'name': 'Clayton Miles Recruitment'},
         'areaServed': {'@type': 'City', 'name': city, 'containedInPlace': {'@type': 'Country', 'name': 'United Kingdom'}} if city else {'@type': 'Country', 'name': 'United Kingdom'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i+1, 'name': name, 'item': BASE+path}
            for i, (name, path) in enumerate(crumbs)
        ]}
    ]}
    if engineering:
        schema['@graph'][0]['serviceType'] = ['Permanent engineering recruitment', 'Temporary engineering staffing', 'Contract engineering recruitment']
    if admin:
        schema['@graph'][0]['serviceType'] = ['Permanent admin recruitment', 'Temporary admin staffing']
    # The location hub describes service coverage rather than a separate service.
    if slug == 'locations':
        schema['@graph'] = schema['@graph'][1:]
    metadata = '\n'.join(f'    <meta {attr}="{key}" content="{escape(value, quote=True)}">' for attr, key, value in [
        ('property', 'og:type', 'website'), ('property', 'og:locale', 'en_GB'),
        ('property', 'og:site_name', 'Clayton Miles Recruitment'), ('property', 'og:title', title),
        ('property', 'og:description', description), ('property', 'og:url', BASE+'/'+slug),
        ('property', 'og:image', BASE+'/images/social-share.png'), ('property', 'og:image:width', '1200'),
        ('property', 'og:image:height', '630'), ('property', 'og:image:alt', 'Clayton Miles Recruitment - UK recruitment specialists'),
        ('name', 'twitter:card', 'summary_large_image'), ('name', 'twitter:title', title),
        ('name', 'twitter:description', description), ('name', 'twitter:image', BASE+'/images/social-share.png'),
        ('name', 'twitter:image:alt', 'Clayton Miles Recruitment - UK recruitment specialists')
    ])
    final_heading, final_copy = FINAL_CTAS.get(slug, ('Tell us about your next hire.', 'Share the job title, location, salary range and hiring timeframe. We will discuss the scope and agree the next steps with you.'))
    if specialism is not None:
        final_heading, final_copy = specialism['final_heading'], specialism['final_copy']
    html = f'''---
layout: null
permalink: /{slug}.html
---
<!DOCTYPE html>
<html lang="en-GB">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    {'<meta name="robots" content="noindex, nofollow">' if draft else ''}
    <title>{escape(title)}</title>
    <meta name="description" content="{escape(description, quote=True)}">
    <link rel="canonical" href="{BASE}/{slug}">
    <link rel="icon" href="/images/logo-square.png" type="image/png">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="/styles/styles.css">
    <link rel="stylesheet" href="/styles/recruitment-services.css">
    <script src="/scripts/site-header.js"></script>
    <script src="/scripts/site-footer.js"></script>
    {animation_scripts}
    {'<script src="/scripts/mobile-map-picker.js" defer></script><script src="/scripts/location-explorer.js" defer></script>' if slug == "locations" or city else ""}
    {metadata}
    <script type="application/ld+json">{json.dumps(schema, ensure_ascii=True)}</script>
</head>
<body class="{body_class}">
    <site-header></site-header>
    <main>
    <section class="hgv-hero" aria-labelledby="page-title">
        <div class="home-container hgv-hero-inner">
            <nav class="hgv-breadcrumb" aria-label="Breadcrumb">{crumb_html}</nav>
            {hero_pill}
            {hero_heading}
            <p>{intro}</p>
            <div class="hero-actions"><a class="button button-light hero-hire-cta" href="{contact}">{cta_icon}<span>{'Find Admin Staff Within 48 Hours' if admin else cta}</span></a></div>
            <a class="seo-candidate-link" href="/vacancies.html">Looking for work? View current vacancies</a>
        </div>
    </section>
    {trust_strip}
    {body}
    {section('' if admin_layout else 'Employer questions', 'Employer FAQs' if admin_layout else 'What employers ask us', faq(faqs), True, identifier='faq') if faqs else ''}
    <section class="home-section contact-section hgv-final-cta"><div class="home-container contact-panel">
        {'' if admin_layout else '<span class="section-pill">Talk to our team</span>'}<h2>{final_heading}</h2>
        <p>{final_copy}</p>
        <div class="contact-actions"><a class="button button-dark" href="{contact}">{cta}</a><a class="button button-outline" href="tel:+447355701322">Call 07355 701322</a></div>
    </div></section>
    </main>
    <site-footer></site-footer>
</body>
</html>
'''
    if admin_layout and not admin:
        html = '\n'.join(line.rstrip() for line in html.split('\n'))
    target = ROOT / ('docs/seo/location-drafts' if draft else 'pages') / (slug.replace('/', '-')+'.html')
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding='utf-8')
    return target


def build_services():
    from admin_page_content import build_admin_body
    from admin_editorial import FAQS
    page('admin-recruitment', 'Admin Recruitment Agency UK | Clayton Miles', 'Specialist Admin Recruitment Agency',
         'Hire administrators, receptionists, office managers and executive assistants across the UK. Permanent and temporary admin recruitment. Discuss your vacancy.',
         'Hire administrators, receptionists and office managers who can take the pressure off your team. Permanent appointments and temporary cover for busy offices, specialist departments and growing businesses across the UK.',
         build_admin_body(refreshed=True), FAQS, 'Discuss your admin vacancy')

    from hr_page_content import build_hr_body, FAQS as HR_FAQS
    page('hr-recruitment', 'Specialist HR Recruitment Agency UK | Clayton Miles', 'Specialist HR Recruitment Agency',
         'Specialist HR recruitment agency for permanent HR administrators, advisors, managers, business partners and directors across the UK. Discuss your vacancy.',
         'Permanent HR recruitment built around your people, priorities and business. Hire HR administrators, advisors, managers, business partners and directors with the experience your team needs.',
         build_hr_body(), HR_FAQS, 'Find your next HR professional', ('Admin Recruitment', '/admin-recruitment'))

    from engineering_page_content import ENGINEERING
    from specialist_page_content import build_specialist_body
    page('engineering-recruitment', ENGINEERING['title'], ENGINEERING['h1'],
         ENGINEERING['description'], ENGINEERING['hero'], build_specialist_body(ENGINEERING),
         ENGINEERING['faqs'], ENGINEERING['cta'])

    from specialist_page_content import build_specialist_body, SERVICES
    for slug, config in SERVICES.items():
        page(slug, config['title'], config['h1'], config['description'], config['hero'],
             build_specialist_body(config), config['faqs'], config['cta'],
             ('Admin Recruitment', '/admin-recruitment'))

    from engineering_specialism_content import SPECIALISMS
    for slug, config in SPECIALISMS.items():
        page(slug, config['title'], config['h1'], config['description'], config['hero'],
             build_specialist_body(config), config['faqs'], config['cta'],
             ('Engineering Recruitment', '/engineering-recruitment'), specialism=config)


def build_location_hub():
    body = section('Nationwide recruitment', 'Coverage shaped around your vacancy', '<p class="seo-section-copy">Clayton Miles supports employers across the UK. A productive search starts with the real work location: an office address, an operational site, a hybrid attendance pattern or a genuinely remote role. We confirm the practical requirements and candidate availability for each brief.</p><p class="seo-section-copy">Serving a location does not mean we have a physical office there. We work with employers remotely and agree how briefing, interviews and communication will take place.</p>')
    from location_map_content import location_explorer
    from admin_page_content import REGIONS
    from location_shared_sections import service_routes
    body += service_routes()
    body += location_explorer()
    body += section('', 'Permanent and temporary recruitment throughout the UK', '<p class="seo-section-copy">Our service extends beyond the five city guides. From a single office appointment to a business-support function working across several sites, share the role and work base so we can shape the search.</p><dl class="location-national-coverage">' + ''.join(f'<div><dt>{name}</dt><dd>{cities}</dd></div>' for _, name, cities, _ in REGIONS) + '</dl>')
    from location_shared_sections import sectors, service_routes
    body += sectors()
    body += section('Working with you remotely', 'How a location-based search works', checklist([
        '<strong>Share the work base:</strong> include the postcode, expected office days and any additional sites.',
        '<strong>Define the role:</strong> explain responsibilities, systems, salary and required experience.',
        '<strong>Agree the search:</strong> we discuss practical fit, interview arrangements and candidate availability.',
        '<strong>Review the shortlist:</strong> assess the experience alongside travel, attendance and start-date expectations.'
    ]), True)
    page('locations', 'UK Recruitment Locations & Areas We Cover | Clayton Miles', 'Recruitment Across the UK',
         'Explore UK recruitment coverage for permanent hires and temporary staffing. View hiring guides for London, Manchester, Birmingham, Leeds and Edinburgh.',
         'Permanent recruitment and temporary staffing for UK employers across our specialist sectors. Each brief starts with your location, working arrangements and the people your team needs.', body, [
             ('Does covering a city mean you have an office there?', 'No. Service coverage and physical office locations are different. We support employers remotely and do not claim to have an office in every area we serve.'),
             ('Can you recruit for an office-based or hybrid role?', 'Yes. We discuss the work base, required days on site, working hours and travel expectations as part of the brief. A remote recruitment process does not mean the job itself is remote.'),
             ('How do I check coverage for my vacancy?', 'Send the job title, location, salary range and hiring timeframe. We will discuss the requirements, practical reach of the search and candidate availability before agreeing the next steps.')
         ], 'Discuss your UK vacancy')


if __name__ == '__main__':
    build_services()
    build_location_hub()
