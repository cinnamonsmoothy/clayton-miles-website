"""Payroll and document-control copy in the established admin landing-page layout."""
import re
from admin_page_content import build_admin_body, block, icon

SERVICES = {
    'payroll-recruitment': {
        'key': 'payroll',
        'name': 'Payroll',
        'title': 'Payroll Recruitment Agency UK | Clayton Miles',
        'h1': 'Specialist Payroll Recruitment Agency',
        'description': 'Specialist payroll recruitment agency for permanent payroll administrators, officers, specialists and managers. Hire for in-house teams and bureaux UK-wide.',
        'hero': 'Permanent payroll recruitment for in-house teams and payroll bureaux. Find administrators, officers, specialists and managers with the systems experience and processing responsibility your business needs.',
        'cta': 'Discuss your payroll vacancy',
        'intro_title': 'Your specialist partner for payroll recruitment.',
        'lead': 'Reliable payroll professionals bring accuracy, discretion and control to every pay cycle, helping your team meet deadlines and resolve employee queries.',
        'intro': [
            'Clayton Miles is a specialist payroll recruitment agency helping employers hire permanent payroll administrators, officers, specialists and managers across the UK. We shape each search around your pay cycles, employee population, systems and the responsibilities your new hire will own.',
            'Our payroll recruitment specialists look beyond a familiar job title. Payroll administrator recruitment may involve data preparation and employee queries, or independent ownership of a complete pay cycle. We clarify the difference before approaching candidates.',
            'When comparing payroll recruitment agencies, consider how well they understand your operating model. An in-house team supporting one employer needs different experience from a payroll bureau managing multiple client calendars, service expectations and review arrangements.',
            'We discuss end-to-end processing, checking, reconciliations, PAYE, pensions administration and escalation responsibilities where relevant to the brief. System experience with platforms such as Sage, ADP or IRIS is assessed against the work performed; CIPP qualifications are considered where required.',
            'Whether you need to hire a payroll specialist for a technical gap or appoint a manager to lead the function, we agree salary, attendance, confidentiality and start-date expectations early. For connected teams, explore our <a href="/hr-recruitment">HR recruitment</a> and <a href="/admin-recruitment">admin recruitment</a> services.'
        ],
        'tags': ['Payroll recruitment', 'Permanent payroll recruitment', 'Payroll administrators', 'Payroll specialists', 'Payroll managers'],
        'role_heading': 'Payroll recruitment from administrator to head of payroll',
        'role_intro': 'Hire for the actual level of ownership. Our payroll recruitment specialists assess the pay cycles, processing volume, technical complexity and controls that matter to each vacancy.',
        'roles': [
            ('administrator', 'Payroll Administrator Recruitment', 'briefcase-business', ['Payroll administrators', 'Payroll assistants', 'Payroll coordinators', 'Payroll data administrators']),
            ('officer', 'Payroll Officer Recruitment', 'users', ['Payroll officers', 'Senior payroll officers', 'End-to-end payroll officers', 'Pay and pensions officers']),
            ('specialist', 'Payroll Specialist Recruitment', 'search-check', ['Payroll specialists', 'Senior payroll specialists', 'Technical payroll specialists', 'Payroll compliance specialists']),
            ('manager', 'Payroll Manager Recruitment', 'shield-check', ['Payroll managers', 'Payroll operations managers', 'Group payroll managers', 'Payroll bureau managers']),
            ('supervisor', 'Payroll Supervision', 'users', ['Payroll supervisors', 'Payroll team leaders', 'Payroll team managers', 'Payroll review leads']),
            ('analyst', 'Payroll Systems &amp; Analysis', 'cog', ['Payroll analysts', 'Payroll systems specialists', 'Payroll reporting analysts', 'Payroll implementation specialists']),
            ('bureau', 'Payroll Bureau Recruitment', 'briefcase-business', ['Client payroll administrators', 'Bureau payroll specialists', 'Payroll portfolio managers', 'Bureau payroll team leaders']),
            ('leadership', 'Payroll Leadership', 'chart-no-axes-combined', ['Heads of payroll', 'Payroll leads', 'Payroll service managers', 'Payroll transformation leads'])
        ],
        'related_heading': 'Specialist recruitment beyond your payroll team',
        'related': [
            ('hr-recruitment', 'HR Recruitment', 'users', 'Hire HR administrators, advisors, managers and business partners for your wider people function.'),
            ('admin-recruitment', 'Admin Recruitment', 'briefcase-business', 'Find office administrators, coordinators and business support professionals.'),
            ('document-controller-recruitment', 'Document Controller Recruitment', 'search-check', 'Recruit permanent document controllers and leads for technical project information.')
        ],
        'comparison_heading': 'Spend less time recruiting. More time keeping payroll on track.',
        'comparison_intro': 'A payroll staffing agency should understand the detail behind your vacancy. We help define the brief, approach relevant professionals and assess experience against your payroll responsibilities, while your team makes the hiring decision.',
        'pairs': [
            ('Waiting for applications to arrive', 'Targeted search for payroll professionals'),
            ('Writing and advertising vacancies', 'A brief built around your pay cycles'),
            ('Reviewing large volumes of applications', 'Focused payroll candidate shortlists'),
            ('Comparing software names alone', 'Assessment of practical system experience'),
            ('Checking job titles without context', 'Clear processing and sign-off responsibilities'),
            ('Managing interview arrangements', 'Interview and offer coordination'),
            ('Internal time spent on recruitment', 'More time for your payroll priorities')
        ],
        'industry_heading': 'Payroll recruitment across industries.',
        'industries': [
            ('Healthcare', 'stethoscope', '/healthcare-recruitment', 'Payroll support for clinical and non-clinical teams'),
            ('Social Care', 'heart-handshake', '/social-care-recruitment', 'Payroll teams supporting multi-site care workforces'),
            ('Construction', 'warehouse', '#payroll-officer', 'Payroll officers for site-based employee populations'),
            ('Engineering &amp; Manufacturing', 'cog', '/engineering-recruitment', 'Processing experience for shift-based workforces'),
            ('Legal', 'shield-check', '#payroll-administrator', 'Payroll administration for legal practices'),
            ('Education', 'book', '#payroll-specialist', 'Payroll specialists for education employers'),
            ('Logistics &amp; Transport', 'truck', '/logistics-transport-recruitment', 'Payroll support for distributed operations'),
            ('Property &amp; Real Estate', 'house-heart', '#payroll-manager', 'Payroll oversight for regional and office teams'),
            ('Finance &amp; Accountancy', 'credit-card', '#payroll-bureau', 'Payroll bureau and client portfolio appointments'),
            ('Professional Services', 'briefcase-business', '#payroll-analyst', 'Payroll systems, reporting and specialist roles'),
            ('Hospitality', 'concierge-bell', '/hospitality-recruitment', 'Payroll teams supporting variable working patterns'),
            ('Automotive', 'car-front', '/automotive-recruitment', 'Payroll support for dealership and service teams')
        ],
        'support_heading': 'Helping employers build dependable payroll teams.',
        'support_copy': 'Hiring a payroll specialist starts with understanding the work they must own. We discuss deadlines, controls, employee queries and the handover between payroll, HR and finance, so your shortlist reflects the responsibilities of the vacancy.',
        'stats': [('Focused', 'shortlists built around your pay cycles'), ('Permanent', 'appointments for in-house teams and bureaux'), ('UK-wide', 'searches shaped around your work base')],
        'process_brief': 'Share the payroll role, pay cycles, employee population, systems, responsibilities, salary and working arrangements. We agree the essential experience and any training available.',
        'process_shortlist': 'Meet payroll professionals assessed against your processing, systems and control requirements. We discuss practical experience, motivation and availability, with timing shaped by the brief and the people available.',
        'coverage': 'Our payroll recruitment agency supports permanent hiring across the UK, including London, Manchester, Birmingham, Leeds and Edinburgh. We agree the work base, office attendance and any travel requirements before starting the search.',
        'faqs': [
            ('How do I choose between payroll recruitment agencies?', 'Look for payroll recruitment specialists who clarify your pay cycles, systems, employee population and processing responsibilities. We agree the scope and essential experience before searching, whether you need an in-house appointment or a payroll bureau hire.'),
            ('What does a payroll recruitment agency charge?', 'We agree a role-specific fee and placement terms before starting. Our permanent payroll recruitment service has no upfront search fee; you pay upon a successful placement in line with those terms.'),
            ('Do you support payroll administrator recruitment?', 'Yes. When comparing payroll administrator recruitment agencies, explain whether the role supports selected processing stages or owns a complete cycle. We recruit payroll administrators, assistants and coordinators against the responsibilities your team needs.'),
            ('Can you help us hire a payroll specialist?', 'Yes. Share the technical work, pay rules, systems and employee queries the person must handle. We distinguish practical specialist experience from general processing support and agree the essential requirements.'),
            ('Do you recruit payroll managers and officers?', 'Yes. Payroll manager recruitment includes clarifying team size, controls, sign-off and service delivery. Payroll officer recruitment focuses on the stages of processing and employee support the officer will own.'),
            ('Do you recruit for payroll bureaux?', 'Yes. We discuss client portfolio size, pay calendars, client contact, software and checking arrangements so the search reflects your bureau environment.'),
            ('Which systems and qualifications can you include?', 'Tell us your platform, such as Sage, ADP or IRIS, and the workflows the person needs to perform. CIPP qualifications are considered where required. Candidate availability with a particular background is confirmed during the search.'),
            ('Is this permanent recruitment or outsourced payroll processing?', 'This service helps employers hire permanent payroll employees. Your appointed employee joins your team or bureau; we do not process your payroll through this recruitment service. Discuss temporary or contract requirements separately.')
        ]
    },
    'document-controller-recruitment': {
        'key': 'document-control',
        'name': 'Document controller',
        'title': 'Document Controller Recruitment Agency UK | Clayton Miles',
        'h1': 'Specialist Document Controller Recruitment Agency',
        'description': 'Specialist document controller recruitment agency for permanent controllers, leads and managers across construction and engineering projects throughout the UK.',
        'hero': 'Permanent document controller recruitment for construction, engineering and technical project teams. Hire controllers, leads and managers with experience suited to your systems, workflows and project stage.',
        'cta': 'Discuss your document control vacancy',
        'intro_title': 'Your specialist partner for document controller recruitment.',
        'lead': 'Experienced document controllers keep the right information moving, maintain revision discipline and help project teams work from accurate records.',
        'intro': [
            'Clayton Miles is a document controller recruitment agency helping UK employers hire permanent document controllers, senior controllers, leads and document control managers. Each search starts with your project environment, information workflows and the responsibilities your new hire will own.',
            'When comparing document controller recruitment agencies, look beyond a matching job title or software name. A controller maintaining established registers needs different experience from a lead setting up workflows or a manager overseeing information delivery across several projects.',
            'Our specialist document controller recruitment approach covers revision tracking, transmittals, approvals, distribution and handover requirements. We clarify contributors, reviewers, deadlines and escalation routes before approaching candidates.',
            'Construction document controller recruitment and engineering document controller recruitment can involve different disciplines, deliverables and client interfaces. We assess the project experience you require and discuss platforms such as Aconex, Asite, Viewpoint, SharePoint or Autodesk Construction Cloud where relevant to your brief.',
            'For document controller recruitment UK-wide, share the work base, site attendance, project stage, salary and intended start date. Permanent document controller recruitment is shaped around the long-term role, with related support available through our <a href="/engineering-recruitment">engineering recruitment</a> and <a href="/admin-recruitment">admin recruitment</a> services.'
        ],
        'tags': ['Document controller recruitment', 'Document control recruitment', 'Permanent appointments', 'Construction', 'Engineering'],
        'role_heading': 'Specialist document controller recruitment across your project team',
        'role_intro': 'From maintaining registers to leading a document control function, we assess system experience, workflow ownership and the project responsibilities behind each appointment.',
        'roles': [
            ('controller', 'Document Controller Recruitment', 'briefcase-business', ['Document controllers', 'Project document controllers', 'Site document controllers', 'Document control coordinators']),
            ('senior', 'Senior Document Controller Recruitment', 'shield-check', ['Senior document controllers', 'Senior project controllers', 'Quality review responsibilities', 'Complex revision workflows']),
            ('lead', 'Lead Document Controller Recruitment', 'users', ['Lead document controllers', 'Document control team leads', 'Workflow oversight', 'Contributor coordination']),
            ('manager', 'Document Control Manager Recruitment', 'chart-no-axes-combined', ['Document control managers', 'Document control leads', 'Team and process oversight', 'Information delivery reporting']),
            ('technical', 'Technical Document Controller Recruitment', 'cog', ['Technical document controllers', 'Engineering documentation coordinators', 'Technical records controllers', 'Drawing register coordination']),
            ('construction', 'Construction Document Controllers', 'warehouse', ['Site documentation', 'Drawing revisions', 'Submittal tracking', 'Contractor information flow']),
            ('engineering', 'Engineering Document Controllers', 'search-check', ['Technical submissions', 'Discipline coordination', 'Approval workflows', 'Engineering records']),
            ('handover', 'Project Handover &amp; Records', 'book', ['Handover document controllers', 'Completion records coordination', 'Final documentation tracking', 'Document register close-out'])
        ],
        'related_heading': 'Specialist recruitment beyond document control',
        'related': [
            ('engineering-recruitment', 'Engineering Recruitment', 'cog', 'Find engineering professionals for the technical responsibilities and delivery needs of your team.'),
            ('admin-recruitment', 'Admin Recruitment', 'briefcase-business', 'Hire project administrators, office coordinators and wider business support professionals.'),
            ('hr-recruitment', 'HR Recruitment', 'users', 'Recruit permanent HR professionals to support your workforce and people priorities.')
        ],
        'comparison_heading': 'Spend less time recruiting. More time delivering your project.',
        'comparison_intro': 'A document control recruitment agency should understand the information flow behind the vacancy. We help define the remit, approach relevant professionals and assess practical experience while your team makes the final hiring decision.',
        'pairs': [
            ('Waiting for applications to arrive', 'Targeted search for document controllers'),
            ('Writing and advertising vacancies', 'A brief built around your project stage'),
            ('Reviewing large volumes of applications', 'Focused document control shortlists'),
            ('Comparing software names alone', 'Assessment of actual workflow experience'),
            ('Checking job titles without context', 'Clear revision, approval and handover responsibilities'),
            ('Managing interview arrangements', 'Interview and offer coordination'),
            ('Internal time spent on recruitment', 'More time for your project priorities')
        ],
        'industry_heading': 'Document controller recruitment across project environments.',
        'industries': [
            ('Construction', 'warehouse', '#document-control-construction', 'Site records, drawing revisions and contractor submissions'),
            ('Engineering', 'cog', '/engineering-recruitment', 'Technical records and discipline-specific documentation'),
            ('Infrastructure', 'route', '#document-control-technical', 'Multi-team information flow and submission tracking'),
            ('Rail', 'route', '#document-control-technical', 'Technical documentation and approval coordination'),
            ('Energy', 'cog', '#document-control-engineering', 'Engineering records and project documentation'),
            ('Manufacturing', 'warehouse', '/engineering-recruitment', 'Technical records, controlled drawings and revisions'),
            ('Residential Projects', 'house-heart', '#document-control-construction', 'Site documentation and handover information'),
            ('Commercial Projects', 'briefcase-business', '#document-control-controller', 'Project registers, submissions and distribution'),
            ('Healthcare Projects', 'stethoscope', '#document-control-technical', 'Technical project records and contributor coordination'),
            ('Education Projects', 'book', '#document-control-handover', 'Delivery documentation and completion records'),
            ('Transport Projects', 'truck', '#document-control-lead', 'Cross-team documentation and workflow oversight'),
            ('Project Handover', 'search-check', '#document-control-handover', 'Final records, traceability and close-out tracking')
        ],
        'support_heading': 'Helping project teams hire the document control support they need.',
        'support_copy': 'Hire a document controller for the work ahead: mobilisation, live delivery, commissioning or handover. We clarify the current backlog, required systems, interfaces and deliverables, then assess candidates against the responsibilities they will take on.',
        'stats': [('Focused', 'shortlists built around project workflows'), ('Permanent', 'controllers, leads and managers'), ('UK-wide', 'searches shaped around your site or office')],
        'process_brief': 'Share the project type, delivery stage, systems, document workflows, reporting line, salary and site requirements. We agree the practical experience your next hire needs.',
        'process_shortlist': 'Meet document control professionals assessed against your systems, revision workflows and project responsibilities. We discuss experience, motivation and availability, with timing shaped by the brief and the people available.',
        'coverage': 'We support document controller recruitment across the UK, including London, Manchester, Birmingham, Leeds and Edinburgh. Share your office or site location, attendance pattern and travel requirements so the search reflects how your project operates.',
        'faqs': [
            ('How do I choose between document controller recruitment agencies?', 'Look for an agency that understands your project stage, systems, revision workflows and deliverables. We clarify the responsibilities behind the title and assess the practical experience needed, from maintaining registers to leading a document control team.'),
            ('What does a document controller recruitment agency charge?', 'We agree the placement fee and terms before starting the search. Our permanent recruitment service has no upfront search fee; payment is due upon a successful placement under those agreed terms.'),
            ('Can you help us hire a document controller permanently?', 'Yes. Permanent document controller recruitment covers controllers, technical controllers, senior and lead controllers, and document control managers. Discuss temporary or contract requirements separately so we can confirm the appropriate service.'),
            ('Do you cover construction and engineering document controller recruitment?', 'Yes. We agree the relevant project environment, systems, disciplines and documentation requirements before searching. Sector and project experience are assessed against the brief rather than assumed from a job title.'),
            ('Can you find candidates with Aconex or Asite experience?', 'We can include required systems such as Aconex, Asite, Viewpoint, SharePoint or Autodesk Construction Cloud in the brief. Tell us which workflows are essential and where training is available. Candidate availability is confirmed during the search.'),
            ('Do you recruit senior, lead and management roles?', 'Yes. Senior document controller recruitment may focus on complex workflows and review responsibilities. Lead document controller recruitment and document control manager recruitment also require clear team, process, client and reporting responsibilities.'),
            ('Do you offer document controller recruitment UK-wide?', 'Yes. We support permanent hiring across England, Scotland, Wales and Northern Ireland. We agree site attendance, travel, salary and start-date expectations for each vacancy. Coverage does not imply an office in every city.'),
            ('How quickly can you introduce document controllers?', 'Timing depends on the project, systems experience, seniority, location and candidate availability. We agree a realistic search plan and confirm notice periods separately from the shortlist timeline.')
        ]
    }
}


def build_specialist_body(config):
    template = build_admin_body()
    sections = re.findall(r'<section\b.*?</section>', template, re.S)
    assert len(sections) == 8, 'Review specialist composition when admin sections change'
    art = sections[0][sections[0].index('        <div class="logistics-intro-art"'):]
    if config.get('animation'):
        art = art.replace('/images/lottie/admin-hr.', '/images/lottie/' + config['animation'] + '.').replace('19.6 7.4 798.0 725.2', '0 10.23 974 699.66').replace('1.1004', '1.3921')
    key = config['key']
    body = '<section class="home-section logistics-intro"><div class="home-container logistics-intro-grid"><div class="logistics-intro-copy">'
    body += f'<h2>{config["intro_title"]}</h2><p class="logistics-intro-lead">{config["lead"]}</p>'
    body += ''.join(f'<p>{copy}</p>' for copy in config['intro'])
    body += '<div class="logistics-specialisms">' + ''.join(f'<span>{tag}</span>' for tag in config['tags']) + '</div></div>' + art
    content = f'<p class="seo-section-copy">{config["role_intro"]}</p><div class="admin-role-grid">'
    for slug, title, symbol, items in config['roles']:
        content += f'<article class="admin-role-card" id="{key}-{slug}"><div class="admin-role-card-top"><span class="admin-role-icon">{icon(symbol)}</span></div><h3>{title}</h3><ul>' + ''.join(f'<li>{item}</li>' for item in items) + '</ul></article>'
    body += block(config['role_heading'], content + '</div>', 'admin-roles-section', 'roles')
    content = '<div class="admin-specialist-grid">'
    for target, title, symbol, copy in config['related']:
        url = target if target.startswith('/') else '/' + target
        label = 'Discuss your vacancy' if url.startswith('/contact.html') else 'Explore the service'
        content += f'<a class="admin-specialist-card" href="{url}"><div class="admin-specialist-top">{icon(symbol)}</div><h3>{title}</h3><p>{copy}</p><span class="admin-specialist-cta">{label}</span></a>'
    content += '</div>'
    body += block(config['related_heading'], content, 'admin-specialists-section')
    content = f'<p class="seo-section-copy">{config["comparison_intro"]}</p><div class="admin-comparison-wrap"><table class="admin-comparison"><caption class="admin-sr-only">Recruiting independently compared with recruiting with Clayton Miles</caption><thead><tr><th scope="col">Recruiting independently</th><th scope="col">Recruiting with Clayton Miles</th></tr></thead><tbody>'
    content += ''.join(f'<tr><td><span aria-hidden="true">&minus;</span>{left}</td><td><span aria-hidden="true">&#10003;</span>{right}</td></tr>' for left, right in config['pairs'])
    content += '</tbody></table></div><p class="admin-comparison-note">' + config.get('comparison_note', 'Search timelines depend on the role, location, required experience and candidate availability. We agree expectations at the start and confirm notice periods before an appointment is agreed.') + '</p>'
    if config.get('mid_cta_href'):
        content += f'<div class="logistics-staffing-action"><a class="button button-dark" href="{config["mid_cta_href"]}">{config["mid_cta_label"]}</a></div>'
    body += block(config['comparison_heading'], content, 'admin-comparison-section')
    content = '<div class="expertise-grid admin-industry-grid">' + ''.join(f'<a class="sector-option" href="{url}"><span class="sector-icon" aria-hidden="true">{icon(symbol)}</span><span class="sector-label">{title}</span><span class="admin-industry-roles">{copy}</span></a>' for title, symbol, url, copy in config['industries']) + '</div>'
    body += block(config['industry_heading'], content, 'admin-industries-section')
    # Keep the visual panel without manufacturing placement statistics or quotes.
    if config.get('show_support', True):
        body += f'<section class="home-section admin-client-section" aria-labelledby="{key}-support-title"><div class="home-container"><div class="section-heading"><h2 id="{key}-support-title">{config["support_heading"]}</h2></div><div class="admin-client-quote"><p>{config["support_copy"]}</p></div><div class="overview-stats">' + ''.join(f'<div><strong>{title}</strong><span>{copy}</span></div>' for title, copy in config['stats']) + '</div></div></section>'
    process = sections[6]
    if config.get('process_steps'):
        process = re.sub(r'(<h2\b[^>]*>).*?(</h2>)', lambda match: match[1] + config['process_heading'] + match[2], process, count=1, flags=re.S)
        titles = iter(title for title, copy in config['process_steps'])
        paragraphs = iter(copy for title, copy in config['process_steps'])
        process = re.sub(r'<h3>.*?</h3>', lambda match: '<h3>' + next(titles) + '</h3>', process, flags=re.S)
        process = re.sub(r'<p>.*?</p>', lambda match: '<p>' + next(paragraphs) + '</p>', process, flags=re.S)
    else:
        process = process.replace('Admin recruitment made simple.', config['name'] + ' recruitment made simple.')
        process = process.replace('Share the admin role, responsibilities, systems, location, salary and working arrangements. We agree what the right person needs to bring.', config['process_brief'])
        process = process.replace('We aim to introduce suitable admin candidates within 48 hours. We discuss experience, motivation and availability against your brief, with timing shaped by the role and the people available.', config['process_shortlist'])
    body += process
    coverage = sections[7].replace('Admin recruitment', config['name'] + ' recruitment')
    coverage = coverage.replace('From small independent businesses to multi-site organisations, our nationwide admin staffing agency supports permanent administrative recruitment across the UK.', config['coverage'])
    if config.get('coverage_heading'):
        coverage = re.sub(r'(<h2\b[^>]*>).*?(</h2>)', lambda match: match[1] + config['coverage_heading'] + match[2], coverage, count=1, flags=re.S)
    body += coverage
    return body
