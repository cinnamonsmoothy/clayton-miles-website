"""HR service copy using the admin page's established components and section order."""
import re
from admin_page_content import build_admin_body, block, icon

FAQS = [
    ('How do I choose between HR recruitment agencies?', 'Look for an agency that understands the responsibilities behind the title, your workforce and the experience the role requires. Specialist HR recruitment agencies should explain how they assess candidates, agree fees upfront and communicate throughout the search. We start with a detailed brief and assess candidates against your requirements.'),
    ('How much do HR recruitment companies charge?', 'Fees depend on the role, salary and agreed search requirements. Our permanent HR recruitment service has no upfront search fee; you pay upon a successful placement under the terms agreed before the search begins. Contact us for a role-specific quote.'),
    ('How quickly can you find HR professionals?', 'Timing depends on seniority, specialist experience, salary, location and candidate availability. We agree a realistic search plan at the start and confirm notice periods separately from shortlist timing.'),
    ('What HR roles do you recruit for?', 'Our human resources recruiters support permanent appointments across HR administration, advisory work, management, business partnering and leadership, including HR directors. We also discuss talent acquisition, employee relations, learning and development, reward and HR systems requirements.'),
    ('Can you act as our HR manager recruitment agency?', 'Yes. We clarify whether your HR manager will lead a standalone function or work within an established team, including employee-relations responsibilities, policy ownership, reporting lines and any direct reports.'),
    ('Do HR candidates need CIPD qualifications?', 'That depends on the vacancy. We agree which qualifications or memberships are essential and assess relevant experience alongside them. We do not assume every role needs the same qualification.'),
    ('Do you support HR recruitment in London and other UK cities?', 'Yes. We support employers in London, Manchester, Birmingham, Leeds and Edinburgh, as well as elsewhere across the UK. We agree the work base, office attendance and travel requirements for each search. Service coverage does not imply a physical office in each city.'),
    ('What happens if a candidate leaves shortly after starting?', 'Contact us to discuss the support available under your agreed placement terms. Any replacement arrangements, qualifying period and conditions are confirmed before the search begins.')
]


def build_hr_body():
    # Reuse the exact admin layout, animation and interactive map; supply HR copy.
    template = build_admin_body()
    sections = re.findall(r'<section\b.*?</section>', template, re.S)
    assert len(sections) == 8, 'Review HR composition when admin sections change'
    art = sections[0][sections[0].index('        <div class="logistics-intro-art"'):]
    body = '''<section class="home-section logistics-intro"><div class="home-container logistics-intro-grid"><div class="logistics-intro-copy">
        <h2>Your specialist partner for HR recruitment.</h2>
        <p class="logistics-intro-lead">Great HR professionals help your people thrive, give managers confidence and turn business priorities into practical action.</p>
        <p>Clayton Miles is a specialist HR recruitment agency helping UK employers hire permanent people professionals, from HR administrators and advisors to managers, business partners and directors. Every search starts with the responsibilities your new hire will own and the workforce they will support.</p>
        <p>As a human resources recruitment agency, we look beyond the job title. An HR Advisor managing employee-relations casework needs different experience from an HR Business Partner supporting organisational change or an HR Director shaping people strategy.</p>
        <p>When comparing HR recruitment agencies, a clear understanding of your business matters. We discuss employee population, sites, reporting lines, HR systems, stakeholder expectations and the balance of operational and strategic work before approaching candidates.</p>
        <p>Your HR recruitment specialist will clarify essential experience, salary, working arrangements and qualification requirements, including CIPD where relevant. You receive a focused shortlist built around the actual remit.</p>
        <p>For connected functions, explore our <a href="/payroll-recruitment">payroll recruitment</a>, <a href="/admin-recruitment">admin and business support recruitment</a> and <a href="/document-controller-recruitment">document controller recruitment</a> services.</p>
        <div class="logistics-specialisms"><span>HR recruitment</span><span>Permanent HR recruitment</span><span>HR managers</span><span>HR business partners</span><span>HR leadership</span></div>
        </div>''' + art
    roles = [
        ('administrator', 'HR Administrator Recruitment', 'briefcase-business', ['HR administrators', 'HR assistants', 'HR coordinators', 'People administrators']),
        ('advisor', 'HR Advisor Recruitment', 'users', ['HR advisors', 'Senior HR advisors', 'People advisors', 'Employee relations advisors']),
        ('manager', 'HR Manager Recruitment', 'shield-check', ['HR managers', 'People managers', 'HR operations managers', 'Standalone HR managers']),
        ('business-partner', 'HR Business Partner Recruitment', 'chart-no-axes-combined', ['HR business partners', 'Senior HR business partners', 'People business partners', 'Regional HR business partners']),
        ('director', 'HR Director Recruitment', 'briefcase-business', ['HR directors', 'People directors', 'Heads of HR', 'Heads of people']),
        ('talent', 'Talent Acquisition', 'search-check', ['Talent acquisition specialists', 'Talent acquisition managers', 'Internal recruiters', 'Resourcing partners']),
        ('development', 'Learning &amp; Development', 'book', ['L&amp;D coordinators', 'L&amp;D advisors', 'L&amp;D managers', 'Learning partners']),
        ('specialist', 'Specialist HR Functions', 'cog', ['Employee relations specialists', 'Reward specialists', 'HRIS specialists', 'People analysts'])
    ]
    content = '<p class="seo-section-copy">Permanent HR recruitment across every stage of your people function. We assess the employee-relations experience, systems knowledge and stakeholder responsibilities that matter to each appointment.</p><div class="admin-role-grid">'
    for slug, title, symbol, items in roles:
        content += f'<article class="admin-role-card" id="hr-{slug}"><div class="admin-role-card-top"><span class="admin-role-icon">{icon(symbol)}</span></div><h3>{title}</h3><ul>' + ''.join(f'<li>{item}</li>' for item in items) + '</ul></article>'
    body += block('Specialist HR recruitment from administrator to director', content + '</div>', 'admin-roles-section', 'roles')
    related = [
        ('admin-recruitment', 'Admin Recruitment', 'users', 'Hire office administrators, receptionists and business support professionals to keep your organisation running smoothly.'),
        ('payroll-recruitment', 'Payroll Recruitment', 'credit-card', 'Recruit payroll administrators, specialists and managers for the pay cycles, systems and controls your team needs.'),
        ('document-controller-recruitment', 'Document Controller Recruitment', 'search-check', 'Find permanent document controllers and leads for technical records, project workflows and handover requirements.')
    ]
    content = '<div class="admin-specialist-grid">' + ''.join(f'<a class="admin-specialist-card" href="/{slug}"><div class="admin-specialist-top">{icon(symbol)}</div><h3>{title}</h3><p>{copy}</p><span class="admin-specialist-cta">Explore the service</span></a>' for slug, title, symbol, copy in related) + '</div>'
    body += block('Specialist recruitment beyond your HR team', content, 'admin-specialists-section')
    pairs = [
        ('Waiting for applications to arrive', 'Targeted search for HR professionals'),
        ('Writing and advertising vacancies', 'A brief built around your people function'),
        ('Reviewing large volumes of applications', 'Focused HR candidate shortlists'),
        ('Contacting candidates individually', 'Candidate engagement and screening'),
        ('Comparing job titles alone', 'Assessment against the actual HR remit'),
        ('Managing interview arrangements', 'Interview and offer coordination'),
        ('Internal time spent on recruitment', 'More time for your people priorities')
    ]
    content = '<p class="seo-section-copy">When comparing HR recruitment companies, consider the work behind the shortlist. Our human resources recruiters help define the brief, approach relevant professionals and coordinate the search, while your team makes the hiring decision.</p><div class="admin-comparison-wrap"><table class="admin-comparison"><caption class="admin-sr-only">Recruiting independently compared with recruiting with Clayton Miles</caption><thead><tr><th scope="col">Recruiting independently</th><th scope="col">Recruiting with Clayton Miles</th></tr></thead><tbody>'
    content += ''.join(f'<tr><td><span aria-hidden="true">&minus;</span>{left}</td><td><span aria-hidden="true">&#10003;</span>{right}</td></tr>' for left, right in pairs)
    content += '</tbody></table></div><p class="admin-comparison-note">Search timelines depend on the role, location, required experience and candidate availability. We agree expectations at the start and confirm notice periods before an appointment is agreed.</p>'
    body += block('Spend less time recruiting. More time supporting your people.', content, 'admin-comparison-section')
    industries = [
        ('Healthcare', 'stethoscope', '/healthcare-recruitment', 'HR support for clinical and non-clinical workforces'),
        ('Social Care', 'heart-handshake', '/social-care-recruitment', 'People teams supporting multi-site care services'),
        ('Construction', 'warehouse', '#hr-manager', 'HR managers and advisors for site-based teams'),
        ('Engineering &amp; Manufacturing', 'cog', '/engineering-recruitment', 'HR support for technical and production teams'),
        ('Legal', 'shield-check', '#hr-business-partner', 'People professionals for legal practices'),
        ('Education', 'book', '#hr-advisor', 'HR support for education workforces'),
        ('Logistics &amp; Transport', 'truck', '/logistics-transport-recruitment', 'HR teams supporting distributed operations'),
        ('Property &amp; Real Estate', 'house-heart', '#hr-manager', 'People support for office and regional teams'),
        ('Finance &amp; Accountancy', 'credit-card', '#hr-specialist', 'HR operations, reward and specialist people roles'),
        ('Professional Services', 'briefcase-business', '#hr-business-partner', 'Business partnering and HR leadership'),
        ('Hospitality', 'concierge-bell', '/hospitality-recruitment', 'People teams supporting customer-facing businesses'),
        ('Automotive', 'car-front', '/automotive-recruitment', 'HR support across dealership and service teams')
    ]
    content = '<div class="expertise-grid admin-industry-grid">' + ''.join(f'<a class="sector-option" href="{url}"><span class="sector-icon" aria-hidden="true">{icon(symbol)}</span><span class="sector-label">{title}</span><span class="admin-industry-roles">{copy}</span></a>' for title, symbol, url, copy in industries) + '</div>'
    body += block('HR recruitment across industries.', content, 'admin-industries-section')
    # Match the proof panel layout without inventing HR testimonials or statistics.
    body += '''<section class="home-section admin-client-section" aria-labelledby="hr-support-title"><div class="home-container"><div class="section-heading"><h2 id="hr-support-title">Helping employers build the HR team they need.</h2></div><div class="admin-client-quote"><p>Whether you are making your first HR appointment, strengthening an established team or hiring a people leader, we shape the search around your organisation. We clarify what the person must deliver, who they will support and the experience they need to bring.</p></div><div class="overview-stats"><div><strong>Focused</strong><span>shortlists built around your brief</span></div><div><strong>Permanent</strong><span>HR appointments at every level</span></div><div><strong>UK-wide</strong><span>searches shaped around your location</span></div></div></div></section>'''
    process = sections[6].replace('Admin recruitment made simple.', 'HR recruitment made simple.').replace('Share the admin role, responsibilities, systems, location, salary and working arrangements.', 'Share the HR role, workforce size, responsibilities, systems, location, salary and working arrangements.').replace('We aim to introduce suitable admin candidates within 48 hours.', 'We introduce HR professionals whose experience matches your brief.')
    body += process
    coverage = sections[7].replace('Admin recruitment', 'HR recruitment').replace('our nationwide admin staffing agency supports permanent administrative recruitment across the UK.', 'our HR recruitment agency supports permanent appointments across the UK. We recruit for employers in London, Manchester, Birmingham, Leeds and Edinburgh, alongside teams elsewhere in England, Scotland, Wales and Northern Ireland.')
    body += coverage
    return body
