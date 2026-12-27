"""Build the static service pages specified in the December 2026 SEO briefs.

Uses the existing sector components. Location coverage was confirmed by Hamza.
"""
from pathlib import Path
from html import escape, unescape
import json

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


def page(slug, title, h1, description, intro, body, faqs, cta, parent=None, draft=False, city=None):
    admin = slug == 'admin-recruitment'
    body_class = ('home-page sector-landing-page hgv-page logistics-page seo-admin-page'
                  if admin else 'home-page hgv-page logistics-page seo-service-page')
    hero_heading = ('''<h1 id="page-title" class="fitted-sector-heading"><span class="logistics-hero-line logistics-hero-line-one">Specialist Admin</span><span class="logistics-hero-line logistics-hero-line-two">Recruitment Agency</span><span class="logistics-hero-line logistics-hero-line-three">Finding you</span><span class="logistics-hero-line logistics-hero-line-four"><span class="logistics-dynamic-role" data-rotating-roles="Administrators|Office Managers|Executive Assistants|Receptionists">Administrators</span></span></h1>'''
                    if admin else f'<h1 id="page-title">{h1}</h1>')
    hero_pill = '' if admin else f'<span class="section-pill">{"UK coverage" if slug == "locations" else "Permanent &amp; temporary recruitment" if city else "Permanent recruitment"}</span>'
    animation_scripts = ('''<script src="/scripts/vendor/lottie_svg.min.js" defer></script>
    <script src="/images/lottie/admin-hr.js" defer></script>
    <script src="/scripts/admin-coverage.js" defer></script>
    <script src="/scripts/sector-pages.js" defer></script>''' if admin else '')
    cta_icon = ('<span class="cta-bolt" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m13 2-8 12h6l-1 8 8-12h-6z"/></svg></span>' if admin else '')
    trust_strip = ('''<section class="admin-trust-strip" aria-label="Recruitment benefits">
        <ul class="home-container admin-trust-grid">
            <li><svg viewBox="0 0 24 24" aria-hidden="true"><use href="/images/lucide-icons.svg#credit-card"/></svg><div><strong>No upfront fees</strong><span>Pay upon successful placement</span></div></li>
            <li><svg viewBox="0 0 24 24" aria-hidden="true"><use href="/images/lucide-icons.svg#route"/></svg><div><strong>Nationwide</strong><span>London &amp; UK-wide</span></div></li>
            <li><svg viewBox="0 0 24 24" aria-hidden="true"><use href="/images/lucide-icons.svg#users"/></svg><div><strong>25+</strong><span>Years collective experience</span></div></li>
        </ul>
    </section>''' if admin else '')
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
    {'<script src="/scripts/location-explorer.js" defer></script>' if slug == "locations" or city else ""}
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
    {section('' if admin else 'Employer questions', 'Employer FAQs' if admin else 'What employers ask us', faq(faqs), True, identifier='faq') if faqs else ''}
    <section class="home-section contact-section hgv-final-cta"><div class="home-container contact-panel">
        {'' if admin else '<span class="section-pill">Talk to our team</span>'}<h2>{'10-minute phone call.<br>Admin staff in 48 hours.' if admin else 'Tell us about your next hire.'}</h2>
        <p>{'Tell us about your next hire: the role, location, salary and systems your team uses. We aim to introduce suitable admin candidates within 48 hours, subject to the brief and candidate availability.' if admin else 'Share the job title, location, salary range and hiring timeframe. We will discuss the scope and agree the next steps with you.'}</p>
        <div class="contact-actions"><a class="button button-dark" href="{contact}">{cta}</a><a class="button button-outline" href="tel:+447355701322">Call 07355 701322</a></div>
    </div></section>
    </main>
    <site-footer></site-footer>
</body>
</html>
'''
    target = ROOT / ('docs/seo/location-drafts' if draft else 'pages') / (slug.replace('/', '-')+'.html')
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding='utf-8')
    return target


def build_services():
    from admin_page_content import build_admin_body, FAQS
    page('admin-recruitment', 'Admin Recruitment Agency UK | Clayton Miles', 'Specialist Admin Recruitment Agency',
         'Recruit permanent admin, office support and business support professionals across the UK. Discuss your vacancy with Clayton Miles Recruitment.',
         'Permanent admin, office support and business support recruitment built around the work your team needs done. Tell us the role, systems and working arrangements; we will shape a focused search.',
         build_admin_body(), FAQS, 'Discuss your admin vacancy')

    body = section('People professionals', 'HR professionals we recruit', cards([
        ('HR operations and advice', 'HR administrators and coordinators maintain records and support employee processes. HR advisors take on more casework and manager guidance. We clarify the balance of administration, employee relations and independent advice.'),
        ('Management and leadership', 'HR managers, HR business partners, heads of HR and HR directors have different levels of team, policy and organisational responsibility. We agree decision-making authority, reporting lines and the relationship with business leaders.'),
        ('Specialist people functions', 'Talent acquisition, learning and development, employee relations, reward and HRIS briefs need a clear specialist scope. We discuss the systems, programmes and stakeholders the role will be responsible for.')
    ]))
    body += section('Choose the right scope', 'HR hiring by business need', cards([
        ('Your first HR hire', 'Clarify what stays with business leaders or external advisers and what the new hire must own. A first appointment may need practical process-building experience alongside the confidence to guide managers.'),
        ('A growing HR team', 'Define how the new role fits existing administrators, advisors and leadership. The brief should identify casework volumes, employee groups, sites and the handover between generalist and specialist work.'),
        ('Specialist or leadership capability', 'Separate a defined technical gap from broader leadership responsibility. A systems specialist, employee-relations lead and head of HR need different evidence of delivery and stakeholder influence.')
    ]), True)
    body += section('Seniority and responsibility', 'Compare the HR role your business needs', matrix('HR seniority and scope comparison', ['Role', 'Typical scope', 'Hiring consideration'], [
        ('HR administrator', 'Employee records, onboarding coordination and routine people-process administration.', 'Which tasks need independent ownership, and what system training is available?'),
        ('HR advisor', 'Manager guidance, employee-relations casework and application of policies.', 'How complex is the casework, and when is escalation expected?'),
        ('HR manager', 'Day-to-day people-function oversight, policies and potentially a team.', 'Does the role own the whole function or report into an established HR leader?'),
        ('HR business partner', 'Working with leaders on people priorities, organisational needs and change.', 'Which business units, stakeholders and decisions fall within the remit?'),
        ('Head of HR', 'People-function leadership, priorities, governance and management of capability.', 'What authority, resources and expectations come with the leadership remit?')
    ]))
    body += section('Assessment against your brief', 'What we assess in an HR candidate', '<div class="hgv-split"><div class="hgv-copy"><h3>Experience relevant to the actual remit</h3><p>We discuss employee-relations experience, stakeholder communication, HR systems, policy and process work, and the environments the candidate has supported. A familiar job title alone does not establish fit.</p><p>CIPD qualifications are included in the assessment where you require them. We do not assume that every role needs the same qualification or that every candidate holds one. For shared HR and pay responsibilities, see our ' + link('payroll-recruitment', 'payroll recruitment service') + '.</p></div><aside class="hgv-check-panel"><h3>Your HR vacancy intake checklist</h3>' + checklist([
        'Employee population, HR team size and number of sites.', 'Employee-relations scope, case complexity and escalation support.', 'HRIS, reporting tools and any planned implementation work.', 'Required qualifications, including CIPD where relevant.', 'Reporting line, stakeholders, budget and decision-making authority.', 'Salary, office attendance and target start date.'
    ]) + '</aside></div>', True)
    body += section('Sector context', 'HR recruitment across sectors', '<p class="seo-section-copy">The operating environment matters: a multi-site care provider, engineering business and hospitality employer can have different workforce patterns and stakeholder needs. We explore those requirements as part of your search. Our existing services include ' + link('social-care-recruitment', 'adult social care') + ', ' + link('engineering-recruitment', 'engineering') + ' and ' + link('hospitality-recruitment', 'hospitality recruitment') + '. For office and business-support roles, return to our ' + link('admin-recruitment', 'admin recruitment hub') + '.</p>')
    body += process('HR') + coverage()
    page('hr-recruitment', 'Specialist HR Recruitment Agency UK | Clayton Miles', 'Specialist HR Recruitment Agency',
         'Hire permanent HR administrators, advisors, managers and business partners across the UK with Clayton Miles Recruitment.',
         'Hire permanent HR professionals with the experience and judgement your people function needs. We build the search around your employee population, priorities and the scope of the role.', body, [
             ('What HR positions do you recruit?', 'Our briefs include HR administrators, coordinators, advisors, managers, business partners and heads of HR, alongside talent acquisition, learning and development, employee relations, reward and HR systems roles.'),
             ('Can you help with our first HR hire?', 'Yes. We will discuss the responsibilities the person must take on, the support available from leaders or external advisers, and whether the brief calls for administrative, advisory or management experience.'),
             ('Do candidates need CIPD qualifications?', 'That depends on your requirements. Tell us which qualification or membership, if any, is essential and why. We distinguish qualification requirements from the experience needed to do the job.'),
             ('Can you recruit an HR business partner?', 'Yes. The brief should define the leaders and business units supported, the people priorities, employee-relations responsibilities and the influence expected of the role.'),
             ('What does permanent HR recruitment cost?', 'We agree the fee and terms for your vacancy before the search begins. Permanent recruitment is offered on a contingency basis with no upfront search fee; contact us for a role-specific quote.'),
             ('Do you recruit across the UK?', 'Yes. Share the work location, office attendance, travel expectations and interview process. We tailor the search to those practical requirements rather than assuming a role is fully remote.')
         ], 'Discuss your HR vacancy', ('Admin Recruitment', '/admin-recruitment'))

    body = section('Permanent payroll appointments', 'Payroll roles we recruit', cards([
        ('Processing and administration', 'Payroll assistants, administrators and officers supporting data input, pay processing, employee queries and payroll records. We identify the point at which support becomes independent end-to-end ownership.'),
        ('Technical and analytical work', 'Payroll specialists and analysts handling complex calculations, reconciliations, reporting or systems work. Define the pay rules, employee groups and technical problems the person needs to handle.'),
        ('Supervision and leadership', 'Payroll supervisors, managers and heads of payroll responsible for calendars, controls, teams and escalation. The brief should make accountability for sign-off, service delivery and change explicit.')
    ]))
    body += section('Two different operating models', 'In-house payroll vs payroll bureau recruitment', cards([
        ('In-house payroll teams', 'An in-house role focuses on one employer or group. The key questions include employee population, pay frequencies, variable pay, interfaces with HR and finance, and the responsibilities retained by any external provider.'),
        ('Payroll bureaux', 'A bureau role may handle several client payrolls with different calendars, systems and service expectations. We clarify portfolio size, client contact, onboarding work, review arrangements and deadline ownership.'),
        ('The scope behind the title', 'A payroll administrator may process selected stages or own the full cycle. We agree who checks input, submits information, reconciles outputs and resolves discrepancies before treating two roles as comparable.')
    ]), True)
    body += section('Systems and technical experience', 'Define the payroll work the person will own', '<p class="seo-section-copy">Tell us which end-to-end payroll responsibilities matter: input checks, reconciliations, PAYE, pensions administration, statutory payments and payroll-calendar control. We assess the experience you require rather than treating a software name as a complete skills assessment.</p><p class="seo-section-copy">Where relevant, the search can specify experience with Sage, ADP, IRIS or your existing payroll platform. Explain versions, integrations, migrations and any training available. CIPP qualifications are considered when required by your brief; they are not assumed for every candidate.</p>')
    body += section('A payroll-specific brief', 'Payroll hiring checklist', matrix('Build the payroll vacancy around responsibility and complexity', ['Brief detail', 'What to specify', 'Why it matters'], [
        ('Pay cycles', 'Weekly, monthly or mixed calendars; cut-offs and processing deadlines.', 'Candidates need experience of the pace and sequence of your payroll.'),
        ('Employee population', 'Headcount, entities, starters and leavers, and variable or complex pay rules.', 'Volume alone does not describe the work or the checks required.'),
        ('End-to-end ownership', 'Input, checking, submissions, reconciliation, queries and sign-off responsibilities.', 'The shortlist should match the actual level of accountability.'),
        ('Systems and change', 'Current platform, interfaces, migration plans and reporting requirements.', 'Separate essential practical knowledge from tools that can be learned.'),
        ('Bureau experience', 'Client portfolio, calendars, client contact and review arrangements.', 'Multiple client deadlines create a different remit from a single-employer payroll.'),
        ('Controls and confidentiality', 'Data access, approval routes, error escalation and handover expectations.', 'Accuracy and discretion need to be assessed in the context of your controls.')
    ]), True)
    body += section('A focused shortlist', 'How we shortlist payroll professionals', '<p class="seo-section-copy">We discuss the pay cycles and employee groups candidates have supported, the stages they personally owned and how they handled queries or discrepancies. System familiarity, confidentiality, motivation and availability are assessed alongside your working arrangements. Employers recruiting a broader people function can also explore ' + link('hr-recruitment', 'HR recruitment') + '; wider office roles sit within our ' + link('admin-recruitment', 'admin recruitment hub') + '.</p>')
    body += process('payroll') + coverage()
    page('payroll-recruitment', 'Specialist Payroll Recruitment Agency UK | Clayton Miles', 'Specialist Payroll Recruitment Agency',
         'Recruit permanent payroll administrators, officers, specialists and managers across the UK for in-house teams and payroll bureaux.',
         'Permanent payroll recruitment for in-house teams and payroll bureaux. Hire for the pay cycles, systems and level of responsibility your organisation needs.', body, [
             ('Can you recruit payroll administrators and managers?', 'Yes. We discuss permanent payroll briefs from assistants and administrators through specialists, supervisors, managers and heads of payroll, with responsibilities defined for each appointment.'),
             ('Do you recruit for payroll bureaux?', 'Yes. Share the client portfolio, pay calendars, software, client-contact requirements and checking arrangements so the search reflects the bureau environment.'),
             ('Which payroll systems can candidates have experience with?', 'Specify your platform, such as Sage, ADP or IRIS, and the work performed in it. Availability of candidates with a particular system background is confirmed during the search.'),
             ('Is CIPP required?', 'Only where your brief requires it. We agree essential qualifications and relevant practical experience before shortlisting.'),
             ('Do you supply permanent staff?', 'This page covers permanent payroll recruitment. Discuss temporary or contract needs separately with our team so we can confirm the appropriate service and availability.'),
             ('Do you outsource payroll processing?', 'This is a recruitment service to help you hire payroll employees. It is not an outsourced payroll-processing service.'),
             ('What are your fees?', 'We agree a role-specific placement fee and terms before starting. Permanent recruitment is offered on a contingency basis with no upfront search fee.')
         ], 'Discuss your payroll vacancy', ('Admin Recruitment', '/admin-recruitment'))

    body = section('Project documentation', 'Document control roles we recruit', cards([
        ('Document controllers', 'Controllers and technical document controllers managing registers, revisions, transmittals and distribution. We clarify whether the role follows established workflows or needs to help create them.'),
        ('Senior and lead controllers', 'Experienced controllers overseeing quality, coordinating contributors and resolving documentation issues. The brief should identify team supervision, review responsibilities and client-facing work.'),
        ('Coordination and management', 'Project documentation coordinators and document control managers supporting project-wide information flow, reporting, governance and handover. We define decision-making authority and interfaces with technical teams.')
    ]))
    body += section('The project environment', 'Sectors and project environments', '<p class="seo-section-copy">Construction and engineering projects can need different document-control experience even when the job titles match. Tell us the project type, disciplines involved, contractual interfaces and documentation deliverables. For infrastructure, rail, energy or manufacturing requirements, we confirm the sector and project experience needed as part of the brief.</p><p class="seo-section-copy">This service focuses on permanent appointments. It complements our ' + link('engineering-recruitment', 'engineering recruitment service') + ' and the wider ' + link('admin-recruitment', 'admin and business-support hub') + '. Contract or temporary staffing needs should be discussed separately.</p>', True)
    body += section('Systems and workflows', 'Document control systems and skills', '<p class="seo-section-copy">Aconex, Asite, Viewpoint, SharePoint and Autodesk Construction Cloud may form part of a brief where those tools are used. Specify the platform and workflow, rather than assuming experience on one project transfers without support.</p><p class="seo-section-copy">We explore revision tracking, document registers, transmittals, approvals, distribution and handover responsibilities. Identify the naming conventions, review routes, reporting and checks the new hire will need to follow or improve.</p>')
    body += section('Hire for the current stage', 'Hiring by project stage', matrix('Project-stage hiring matrix', ['Project stage', 'Documentation duties', 'Experience to look for'], [
        ('Mobilisation', 'Set up registers, access, naming conventions, workflows and reporting arrangements.', 'Experience establishing document-control processes and clarifying responsibilities with project teams.'),
        ('Live delivery', 'Track revisions and approvals, issue transmittals and manage document distribution.', 'Evidence of maintaining accurate information flow across disciplines and resolving review bottlenecks.'),
        ('Commissioning', 'Coordinate technical records, outstanding submissions and completion documentation.', 'Experience tracking deliverables and working with technical contributors against project milestones.'),
        ('Handover', 'Check final records, close documentation gaps and prepare agreed handover information.', 'Experience with completion requirements, traceability and the receiving organisation\'s documentation expectations.')
    ]), True)
    body += section('Make the requirements specific', 'System and workflow intake checklist', checklist([
        '<strong>Project:</strong> sector, delivery stage, expected duration and permanent reporting line.',
        '<strong>Platform:</strong> system, version, access structure and any training available.',
        '<strong>Document flow:</strong> contributors, reviewers, approval steps and distribution rules.',
        '<strong>Controls:</strong> registers, revision conventions, transmittals and audit trail requirements.',
        '<strong>Deliverables:</strong> current backlog, milestones, commissioning or handover expectations.',
        '<strong>Practical fit:</strong> site attendance, travel, salary range and intended start date.'
    ]))
    body += process('document control') + coverage()
    page('document-controller-recruitment', 'Document Controller Recruitment Agency UK | Clayton Miles', 'Specialist Document Controller Recruitment Agency',
         'Hire permanent document controllers and document control leads for engineering, construction and infrastructure projects across the UK.',
         'Permanent hiring for technical document control, construction and engineering teams. Match the appointment to your systems, workflows and project stage.', body, [
             ('Can you recruit permanent document controllers?', 'Yes. This service covers permanent document controllers, technical controllers, senior or lead controllers, documentation coordinators and document control managers.'),
             ('Do you cover construction and engineering?', 'We discuss construction and engineering project requirements, agreeing the relevant project environment, systems and documentation responsibilities before searching.'),
             ('Can you find candidates with Aconex or Asite experience?', 'We can include required systems in the search. Tell us which platform and workflows are essential, what experience is transferable and where training is possible. Candidate availability is confirmed during the search.'),
             ('Do you recruit senior document controllers?', 'Yes. We clarify whether the role includes oversight of other controllers, process ownership, client contact, reporting or management responsibilities.'),
             ('How much does recruitment cost?', 'We agree the fee and terms for the permanent appointment before starting. Our contingency service has no upfront search fee; contact us for a quote based on the role.'),
             ('Do you recruit nationwide?', 'Yes. Share the project location, site-attendance requirements, travel expectations and intended start date so we can shape a practical UK search.')
         ], 'Discuss your document control vacancy', ('Admin Recruitment', '/admin-recruitment'))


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
         'Explore the areas Clayton Miles serves for permanent recruitment, from London to cities across the UK.',
         'Permanent recruitment and temporary staffing for UK employers across our specialist sectors. Each brief starts with your location, working arrangements and the people your team needs.', body, [
             ('Does covering a city mean you have an office there?', 'No. Service coverage and physical office locations are different. We support employers remotely and do not claim to have an office in every area we serve.'),
             ('Can you recruit for an office-based or hybrid role?', 'Yes. We discuss the work base, required days on site, working hours and travel expectations as part of the brief. A remote recruitment process does not mean the job itself is remote.'),
             ('How do I check coverage for my vacancy?', 'Send the job title, location, salary range and hiring timeframe. We will discuss the requirements, practical reach of the search and candidate availability before agreeing the next steps.')
         ], 'Discuss your UK vacancy')


if __name__ == '__main__':
    build_services()
    build_location_hub()
