"""Admin hub content and components; the public page is static HTML."""
from pathlib import Path
from html import escape
import re

ROOT = Path(__file__).resolve().parents[1]


def icon(name):
    if name == 'book':
        return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v16M12 5C9 3 5 3 2 4v15c3-1 7-1 10 2 3-3 7-3 10-2V4c-3-1-7-1-10 1Z"/></svg>'
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><use href="/images/lucide-icons.svg#{name}"/></svg>'


def block(title, content, name='', identifier=''):
    return f'<section class="home-section admin-section {name}"{f" id={identifier}" if identifier else ""}><div class="home-container"><div class="section-heading"><h2>{title}</h2></div>{content}</div></section>'


ROLES = [
    ('medical', 'Medical Admin', 'stethoscope', ['Medical receptionists', 'Medical secretaries', 'Clinical coders', 'Practice managers']),
    ('care', 'Care Admin', 'heart-handshake', ['Care coordinators', 'Care schedulers', 'Rota coordinators', 'Care administrators']),
    ('office', 'Office Support', 'briefcase-business', ['Office managers', 'Receptionists', 'Office administrators', 'Office coordinators']),
    ('legal', 'Legal Admin', 'shield-check', ['Legal secretaries', 'Legal administrators', 'Conveyancing assistants', 'Legal receptionists']),
    ('construction', 'Construction Admin', 'warehouse', ['Site administrators', 'Project administrators', 'Bid coordinators', 'Technical administrators']),
    ('sales', 'Sales Admin', 'chart-no-axes-combined', ['Sales administrators', 'Sales coordinators', 'Order processing staff', 'Sales support executives']),
    ('executive', 'Executive Support', 'users', ['Personal assistants', 'Executive assistants', 'Team assistants', 'Executive support officers']),
    ('education', 'Education Admin', 'book', ['School administrators', 'Admissions officers', 'Exams officers', 'Education coordinators'])
]

REGIONS = [
    ('south-east', 'London & South East', 'London, Reading, Slough, Oxford, Brighton, Southampton', [(-2.2,51.95),(-.5,52.15),(1.8,51.9),(1.8,50.4),(-2.2,50.4)]),
    ('midlands', 'Midlands', 'Birmingham, Coventry, Leicester, Nottingham, Derby', [(-3.2,51.9),(-2.5,53.2),(-.7,53.3),(-.5,52.15),(-2.2,51.95)]),
    ('north-west', 'North West', 'Manchester, Liverpool, Preston, Chester', [(-3.6,53.15),(-1.9,53.15),(-2.0,54.6),(-3.1,55.0),(-3.6,54.8)]),
    ('yorkshire', 'Yorkshire', 'Leeds, Sheffield, Bradford, York, Hull', [(-1.9,53.15),(.5,53.15),(.5,54.6),(-2.0,54.6)]),
    ('east', 'East of England', 'Cambridge, Norwich, Peterborough, Ipswich', [(-.7,52.1),(-.7,53.15),(1.95,53.15),(1.95,51.6),(.6,51.7)]),
    ('south-west', 'South West', 'Bristol, Bath, Exeter, Plymouth', [(-6.4,49.7),(-2.2,49.7),(-2.2,51.95),(-3.2,51.9),(-3.7,51.4),(-6.4,51.4)]),
    ('north-east', 'North East', 'Newcastle, Sunderland, Durham', [(-3.1,55.0),(-2.0,54.6),(.5,54.6),(.5,55.8),(-2.0,55.8)]),
    ('scotland', 'Scotland', 'Edinburgh, Glasgow, Aberdeen, Dundee', [(-8.8,55.55),(-5.1,55.55),(-5.1,54.6),(-3.8,54.6),(-3.1,55.0),(-2.0,55.8),(2,55.8),(2,61.2),(-8.8,61.2)]),
    ('wales', 'Wales', 'Cardiff, Swansea, Newport', [(-5.6,51.3),(-3.7,51.3),(-2.65,51.6),(-2.65,52.7),(-3.0,53.5),(-5.6,53.5)]),
    ('northern-ireland', 'Northern Ireland', 'Belfast, Lisburn, Derry', [(-8.5,53.9),(-5.3,53.9),(-5.3,55.5),(-8.5,55.5)])
]

FAQS = [
    ('How much does an admin recruitment agency charge?', 'The fee depends on the vacancy and agreed placement terms. We discuss the role, salary and scope of the search, then confirm the fee before starting. Contact us for a quote for your administrative appointment.'),
    ('Do I need to pay anything upfront?', 'No. Our permanent recruitment service has no upfront search fee. You pay upon a successful placement, in line with the terms agreed before the search begins.'),
    ('How quickly can you find administrative staff?', 'We aim to introduce suitable administrative candidates within 48 hours for many briefs. Timing depends on the role, required systems, location and candidate availability. We agree a realistic search plan with you at the start.'),
    ('What administrative roles do you recruit for?', 'We recruit across medical and care administration, office support, legal and construction administration, sales support, executive support and education administration. That includes receptionists, office managers, administrators, coordinators, PAs and executive assistants.'),
    ('Can you recruit specialist medical and legal administrators?', 'Yes. We can discuss medical receptionists, medical secretaries, clinical coders, practice managers, legal secretaries, legal administrators, conveyancing assistants and legal receptionists. Relevant systems, sector experience and any required credentials are agreed as part of the brief.'),
    ('Do you recruit permanent office managers and executive assistants?', 'Yes. We clarify the operational responsibilities, diary and stakeholder requirements, systems, confidentiality and level of independent judgement involved before approaching candidates.'),
    ('Do you recruit administrative staff nationwide?', 'Yes. We support permanent administrative recruitment throughout the UK, including England, Scotland, Wales and Northern Ireland. The search reflects the work base, attendance pattern, travel and practical requirements of your vacancy.'),
    ('What happens if a candidate leaves shortly after starting?', 'Contact us so we can discuss replacement support under your agreed placement terms. Our free replacement guarantee is subject to its agreed period and conditions, which we confirm with you before the search begins.')
]


def build_admin_body(refreshed=False):
    body = '''<section class="home-section logistics-intro"><div class="home-container logistics-intro-grid">
        <div class="logistics-intro-copy">
            <h2>Your specialist partner for admin and business support recruitment.</h2>
            <p class="logistics-intro-lead">Strong administrators bring order to busy teams, keep information moving and give colleagues the support they need to do their best work.</p>
            <p>Clayton Miles is a UK admin recruitment agency helping employers hire permanent office administrators, receptionists, office managers, personal assistants, executive assistants and specialist support professionals. We shape each search around the responsibilities your new hire will own and the environment they will work in.</p>
            <p>Administration recruitment starts with the detail behind the job title. An Office Administrator coordinating orders and customer records needs different experience from an Executive Assistant managing senior diaries and confidential correspondence. We discuss systems, workload, communication and independent decision-making before approaching candidates.</p>
            <p>As a business support recruitment agency, we also understand the demands of specialist settings. Medical, care, legal, construction and education teams need people who can work with the right terminology, records, processes and stakeholders.</p>
            <p>For dedicated people, pay and technical documentation functions, explore our <a href="/hr-recruitment">HR recruitment</a>, <a href="/payroll-recruitment">payroll recruitment</a> and <a href="/document-controller-recruitment">document controller recruitment</a> services.</p>
            <p>Whether you are making your first office-support appointment or adding experience to an established team, we clarify salary, location, attendance and start-date expectations early. You receive a focused shortlist of people who understand the role and the opportunity.</p>
            <div class="logistics-specialisms"><span>Admin recruitment</span><span>Office support</span><span>Business support</span><span>Executive assistants</span><span>Medical administration</span></div>
        </div>
        <div class="logistics-intro-art" aria-hidden="true"><div class="sector-animation" data-lottie="/images/lottie/admin-hr.json" data-viewbox="19.6 7.4 798.0 725.2" style="--animation-aspect: 1.1004"><img class="sector-animation-poster" src="/images/lottie/admin-hr.webp" alt="" width="840" height="740" loading="lazy"></div></div>
    </div></section>'''

    role_cards = '<p class="seo-section-copy">Office support recruitment works best when the brief reflects the function. From patient-facing administration to executive support, we assess the systems, responsibilities and sector experience that matter to your team.</p><div class="admin-role-grid">'
    for slug, title, symbol, roles in ROLES:
        role_cards += f'<article class="admin-role-card" id="admin-{slug}"><div class="admin-role-card-top"><span class="admin-role-icon">{icon(symbol)}</span></div><h3>{title}</h3><ul>' + ''.join(f'<li>{role}</li>' for role in roles) + '</ul></article>'
    role_cards += '</div>'
    body += block('Specialist admin recruitment across every business function', role_cards, 'admin-roles-section', 'roles')

    specialists = [
        ('hr-recruitment', 'HR Recruitment', 'users', 'People teams', 'Hire HR administrators, advisors, managers and business partners with experience suited to your employee population and people priorities.'),
        ('payroll-recruitment', 'Payroll Recruitment', 'credit-card', 'Payroll expertise', 'Recruit for the pay cycles, systems, controls and processing responsibilities your in-house team or payroll bureau needs.'),
        ('document-controller-recruitment', 'Document Controller Recruitment', 'search-check', 'Project information', 'Find permanent document controllers and leads who understand technical records, revision workflows and project handover requirements.')
    ]
    specialist_cards = '<div class="admin-specialist-grid">'
    for slug, title, symbol, label, copy in specialists:
        specialist_cards += f'<a class="admin-specialist-card" href="/{slug}"><div class="admin-specialist-top">{icon(symbol)}</div><h3>{title}</h3><p>{copy}</p><span class="admin-specialist-cta">Explore the service</span></a>'
    specialist_cards += '</div>'
    body += block('Specialist recruitment beyond general administration', specialist_cards, 'admin-specialists-section')

    pairs = [
        ('Waiting for applications to arrive', 'Admin candidates within 48 hours'),
        ('Writing and advertising vacancies', 'Targeted candidate search'),
        ('Reviewing large volumes of applications', 'Focused candidate shortlists'),
        ('Contacting candidates individually', 'Candidate engagement and screening'),
        ('Searching multiple candidate sources', 'Dedicated recruitment support'),
        ('Managing interview arrangements', 'Interview coordination'),
        ('Internal time spent on recruitment', 'More time for your core business')
    ]
    comparison = '<p class="seo-section-copy">Working with an office recruitment agency gives you dedicated support through the search. Your team sets the requirements and makes the hiring decision; we help with the work of finding, engaging and coordinating relevant candidates.</p><div class="admin-comparison-wrap"><table class="admin-comparison"><caption class="admin-sr-only">Recruiting independently compared with recruiting with Clayton Miles</caption><thead><tr><th scope="col">Recruiting independently</th><th scope="col">Recruiting with Clayton Miles</th></tr></thead><tbody>'
    comparison += ''.join(f'<tr><td><span aria-hidden="true">&minus;</span>{left}</td><td><span aria-hidden="true">&#10003;</span>{right}</td></tr>' for left, right in pairs)
    comparison += '</tbody></table></div><p class="admin-comparison-note">We aim to introduce suitable administrative candidates within 48 hours. Timing depends on the brief, location and candidate availability; interviews and the final start date are agreed separately.</p>'
    body += block('Spend less time recruiting. More time running your business.', comparison, 'admin-comparison-section')

    industries = [
        ('Healthcare', 'stethoscope', '/healthcare-recruitment', 'Medical secretaries, clinical coders, medical receptionists'),
        ('Social Care', 'heart-handshake', '/social-care-recruitment', 'Care coordinators, schedulers, care administrators'),
        ('Construction', 'warehouse', '/admin-recruitment#admin-construction', 'Site administrators, bid coordinators, project administrators'),
        ('Engineering &amp; Manufacturing', 'cog', '/engineering-recruitment', 'Technical administrators, production administrators'),
        ('Legal', 'shield-check', '/admin-recruitment#admin-legal', 'Legal secretaries, conveyancing assistants'),
        ('Education', 'book', '/admin-recruitment#admin-education', 'School administrators, admissions officers'),
        ('Logistics &amp; Transport', 'truck', '/logistics-transport-recruitment', 'Transport administrators, warehouse administrators'),
        ('Property &amp; Real Estate', 'house-heart', '/contact.html?type=hire&amp;sector=property-admin', 'Property administrators, lettings administrators'),
        ('Finance &amp; Accountancy', 'credit-card', '/contact.html?type=hire&amp;sector=finance-admin', 'Accounts administrators, finance assistants'),
        ('Professional Services', 'briefcase-business', '/admin-recruitment#admin-office', 'Executive assistants, office managers'),
        ('Hospitality', 'concierge-bell', '/hospitality-recruitment', 'Reservations administrators, events coordinators'),
        ('Automotive', 'car-front', '/automotive-recruitment', 'Sales administrators, service administrators')
    ]
    industry_icons = '<div class="expertise-grid admin-industry-grid">' + ''.join(f'<a class="sector-option" href="{url}"><span class="sector-icon" aria-hidden="true">{icon(symbol)}</span><span class="sector-label">{label}</span><span class="admin-industry-roles">{roles}</span></a>' for label, symbol, url, roles in industries) + '</div>'
    body += block('Administrative recruitment across industries.', industry_icons, 'admin-industries-section')

    body += '''<section class="home-section admin-client-section" aria-labelledby="admin-client-title"><div class="home-container">
        <div class="section-heading"><h2 id="admin-client-title">Helping employers find the admin support they need.</h2></div>
        <figure class="admin-client-quote">
            <blockquote><p>&ldquo;We&rsquo;ve used Clayton Miles for a few Medical Receptionist hires now, and they&rsquo;ve always been more than happy to help. We requested a Medical Receptionist on a Friday, and they started the following Monday. I&rsquo;m fully confident offloading our recruitment to them and couldn&rsquo;t recommend them highly enough.&rdquo;</p></blockquote>
            <figcaption>Practice Manager at a private healthcare provider</figcaption>
        </figure>
        <div class="overview-stats">
            <div><strong>95%+</strong><span>fulfilment rate</span></div>
            <div><strong>24–48 hrs</strong><span>candidate turnaround</span></div>
            <div><strong>30+</strong><span>clients nationwide</span></div>
        </div>
    </div></section>'''

    body += '''<section class="admin-process-banner" aria-labelledby="admin-process-title"><div class="home-container admin-process-grid">
        <div class="section-heading admin-process-heading"><h2 id="admin-process-title">Admin recruitment made simple.</h2></div>
        <ol class="admin-process-timeline">
            <li><span class="admin-process-number" aria-hidden="true">1</span><div><h3>Tell us who your team needs.</h3><p>Share the admin role, responsibilities, systems, location, salary and working arrangements. We agree what the right person needs to bring.</p></div></li>
            <li><span class="admin-process-number" aria-hidden="true">2</span><div><h3>Meet a focused shortlist.</h3><p>We aim to introduce suitable admin candidates within 48 hours. We discuss experience, motivation and availability against your brief, with timing shaped by the role and the people available.</p></div></li>
            <li><span class="admin-process-number" aria-hidden="true">3</span><div><h3>Interview. Choose your next hire.</h3><p>We coordinate interviews, feedback and offer discussions. You choose the right person for your team and pay upon a successful placement.</p></div></li>
        </ol>
    </div></section>'''

    # Reuse the site's existing public-domain Natural Earth outline and projection.
    source = (ROOT / 'pages/registered-manager-recruitment.html').read_text(encoding='utf-8')
    outline_tag = re.search(r'<path\b[^>]*\bid="rm-map-clip-path"[^>]*>', source).group(0)
    outline = re.search(r'\bd="([^"]+)"', outline_tag).group(1)
    def project(lon, lat):
        return (300 + ((lon + 8.6) * 49 - 255) * 31 / 49, 615 - (lat - 49.7) * 53)
    controls, polygons = '', ''
    for i, (slug, title, cities, points) in enumerate(REGIONS):
        controls += f'<button type="button" class="admin-region-button" data-region="{slug}" aria-pressed="{"true" if i == 0 else "false"}"><strong>{escape(title)}</strong><span>{cities}</span></button>'
        coords = ' '.join(f'{x:.2f},{y:.2f}' for x, y in (project(*point) for point in points))
        polygons += f'<polygon data-map-region="{slug}" class="{"is-active" if i == 0 else ""}" points="{coords}"/>'
    coverage_copy = '<div class="admin-coverage-copy"><div class="section-heading"><h2>Admin recruitment across the UK.</h2></div><p class="seo-section-copy">From small independent businesses to multi-site organisations, our nationwide admin staffing agency supports permanent administrative recruitment across the UK.</p><p class="admin-coverage-hint">Hover, focus or tap a region to highlight the map.</p>'
    coverage_copy += f'<div class="admin-region-grid" role="group" aria-label="UK recruitment regions">{controls}</div>'
    coverage_copy += '<p class="admin-coverage-links">Explore our <a href="/locations">UK locations hub</a> and hiring guides for <a href="/locations/london">London</a>, <a href="/locations/manchester">Manchester</a>, <a href="/locations/birmingham">Birmingham</a>, <a href="/locations/leeds">Leeds</a> and <a href="/locations/edinburgh">Edinburgh</a>.</p></div>'
    coverage_map = f'''<div class="admin-coverage-map"><div class="admin-map-heading"><span>UK-wide recruitment</span><span class="admin-map-live-dot" aria-hidden="true"></span></div>
        <svg viewBox="0 0 600 650" role="img" aria-labelledby="admin-map-title admin-map-description"><title id="admin-map-title">Admin recruitment across the United Kingdom</title><desc id="admin-map-description">Illustrative service regions. The highlighted area follows the selected region.</desc><defs><path id="admin-map-outline" d="{outline}"/><clipPath id="admin-map-clip"><use href="#admin-map-outline"/></clipPath></defs><use href="#admin-map-outline" class="admin-map-land"/><g clip-path="url(#admin-map-clip)" class="admin-map-regions">{polygons}</g></svg>
        <div class="admin-map-caption"><strong id="admin-map-region-label" aria-live="polite">London &amp; South East</strong><span>Illustrative service regions</span></div></div>'''
    body += f'<section class="home-section admin-section admin-coverage-section" id="coverage"><div class="home-container admin-coverage-layout">{coverage_copy}{coverage_map}</div></section>'
    if refreshed:
        from admin_editorial import improve_admin_body
        body = improve_admin_body(body)
    return body
