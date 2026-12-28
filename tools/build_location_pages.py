"""Build city recruitment pages covering all specialisms and hiring types."""
from build_brief_pages import page, section, cards, link
from location_map_content import location_explorer
from location_shared_sections import sectors, service_routes, recruitment_steps

CITIES = [
    ('London', 'Central, North, South, East and West London, including Westminster, the City, Canary Wharf, Camden, Croydon, Hounslow, Feltham and the Heathrow corridor',
     'A reception team in a clinic, an office in the City and an operational business near Heathrow need different people. We build your search around the work itself, the hours and the experience needed, whether you are planning a permanent appointment or arranging temporary cover.',
     'For a business with several London sites, tell us whether the person will stay at one workplace or move between them. For shift-based cover, include the rota and handover times; for a permanent appointment, explain who the role reports to and what they should take ownership of.'),
    ('Manchester', 'Manchester city centre, Salford, Trafford, Stockport, Bolton and the wider Greater Manchester area',
     'From a professional-services office in the city centre to an operational team in Trafford or Stockport, the right brief starts with the responsibilities. We help employers distinguish an ongoing vacancy from a short-term need for additional capacity.',
     'For a growing Greater Manchester business, permanent recruitment can give a function clear ownership. Temporary support can help with absence, workload peaks or a defined assignment. Share the reason for the hire so we can discuss the right approach.'),
    ('Birmingham', 'Birmingham city centre, Solihull, West Bromwich, Walsall, Dudley and the wider West Midlands',
     'An office-based appointment, a construction project and a manufacturing operation have different recruitment requirements. We discuss the working environment, systems and responsibilities before shaping a permanent search or a temporary staffing brief.',
     'For site-based or multi-site work across the West Midlands, include the primary workplace, working hours and any movement between sites. Explain any required qualifications, site access or equipment so those requirements are considered from the start.'),
    ('Leeds', 'Leeds city centre, Headingley, Holbeck, Bradford, Wakefield and wider West Yorkshire',
     'Leeds employers need support across business services, care, technical and operational teams. We recruit around the work your team needs done, from an ongoing specialist appointment to temporary capacity during an absence or busy period.',
     'If the vacancy supports more than one West Yorkshire workplace, set out the expected working week. For office roles, clarify which responsibilities belong to administration, HR or payroll; for operational roles, include shifts, reporting lines and essential experience.'),
    ('Edinburgh', 'Edinburgh city centre, Leith, South Gyle, Newington, Midlothian and nearby work locations',
     'From office and professional-services teams to care, hospitality and operational employers, we discuss the experience your vacancy needs. Permanent recruitment and temporary staffing begin with the same clear understanding of the role and working arrangements.',
     'Tell us whether you need a long-term appointment, planned absence cover or help for a defined busy period. For roles handling sensitive information or working in regulated settings, explain the relevant systems, checks and responsibilities at the briefing stage.')
]

SPECIALISMS = [
    ('Administration and business support', 'Office administrators, receptionists, office managers and executive support.', 'admin-recruitment'),
    ('HR and payroll', 'People administration, advisory and management roles, plus payroll specialists. ' + link('payroll-recruitment', 'Payroll recruitment'), 'hr-recruitment'),
    ('Healthcare', 'Recruitment for healthcare employers, shaped around the role and required experience.', 'healthcare-recruitment'),
    ('Social care', 'Support for adult social care organisations and their staffing requirements.', 'social-care-recruitment'),
    ("Children?s residential care", 'Recruitment for residential care teams and leadership appointments.', 'childrens-residential-care-recruitment'),
    ('Hospitality', 'Staffing for hospitality businesses, with duties, hours and experience agreed in the brief.', 'hospitality-recruitment'),
    ('Engineering', 'Technical and engineering recruitment for the skills your operation needs.', 'engineering-recruitment'),
    ('Logistics and transport', 'Recruitment for transport, logistics and operational teams.', 'logistics-transport-recruitment'),
    ('Automotive', 'Recruitment support for automotive employers and specialist vacancies.', 'automotive-recruitment'),
    ('Art and galleries', 'Recruitment for gallery and arts businesses.', 'art-gallery-recruitment'),
    ('Document control', 'Project documentation and information-control appointments.', 'document-controller-recruitment')
]


def build():
    for city, areas, context, practical in CITIES:
        body = section('', f'Recruitment for employers across {city}', f'<p class="seo-section-copy">{context}</p><p class="seo-section-copy">You work directly with Clayton Miles to discuss the vacancy, review candidates and coordinate the next steps. We support employers remotely; service coverage does not imply a branch office in every city.</p>')
        body += service_routes(city)
        body += section('', 'Permanent recruitment and temporary staffing', '<div class="location-hiring-options"><article><h3>Find your next permanent hire.</h3><p>Build your team for the long term. We agree responsibilities, salary, essential experience and working arrangements, then search for candidates whose background and expectations fit the appointment.</p><a href="/staffing-solutions.html?type=permanent">Explore permanent recruitment</a></article><article><h3>Get support for a temporary need.</h3><p>Discuss absence cover, a busy period or a defined assignment. Share the duties, dates, hours and experience required. We confirm whether we can support the brief, candidate availability and the applicable terms.</p><a href="/staffing-solutions.html?type=temporary">Explore temporary staffing</a></article></div>')
        body += location_explorer(city)
        body += section('', f'Areas we cover in and around {city}', f'<p class="seo-section-copy">We accept recruitment enquiries across {areas}. We also support employers elsewhere in the UK.</p><p class="seo-section-copy">{practical}</p>')
        body += sectors(city)
        body += recruitment_steps(city)
        faqs = [
            (f'Do you offer permanent recruitment and temporary staff in {city}?', f'Yes. We accept both permanent recruitment and temporary staffing enquiries in {city}. Share the role, sector, location and timeframe so we can confirm the service, availability and terms for your specific requirement.'),
            (f'Which areas of {city} do you cover?', f'We accept enquiries across {areas}. Include the actual work postcode, attendance requirements and any additional sites when discussing your vacancy.'),
            (f'Which industries do you recruit for in {city}?', 'Our specialisms include administration and business support, HR, payroll, healthcare, adult social care, children&#8217;s residential care, hospitality, engineering, logistics and transport, automotive, art and galleries, and document control. We confirm the scope and required experience for each vacancy.'),
            (f'How quickly can you find candidates in {city}?', 'We aim to introduce suitable candidates within 24-48 hours for many vacancies. This depends on the specialism, experience, working arrangements and availability. For temporary cover, tell us the exact dates and start time; we confirm what is achievable before you rely on cover being arranged.'),
            (f'Can you help with short-term or planned absence cover in {city}?', 'Tell us the duties, assignment dates, daily hours and essential experience. We discuss temporary staffing options and confirm candidate availability, rates and arrangements for the brief. Some specialist appointments are best handled as permanent searches.'),
            (f'Can you recruit across several {city} sites?', 'Yes. Explain where the person will work, how often they need to move between locations and any shift or travel requirements. We include those details in the brief and discuss them with candidates.'),
            (f'Do you have a local recruitment branch in {city}?', f'This page describes our recruitment service coverage in {city}, rather than a local branch. You work directly with the Clayton Miles team remotely to brief the vacancy, review introductions and coordinate interviews or assignments.'),
            (f'How much does recruitment in {city} cost?', 'The cost depends on the service, role and agreed terms. Permanent placement fees and temporary assignment rates are different. We confirm the relevant fees or rates and payment terms before proceeding.'),
            (f'How do I brief Clayton Miles on a {city} vacancy?', 'Send the job title, responsibilities, sector, work postcode, pay or salary range and preferred start date. Confirm whether you need a permanent hire or temporary cover; for temporary assignments, include the dates and working hours.')
        ]
        descriptions = {
            'London': 'Hire permanent staff or arrange temporary cover in London. Recruitment for office support, healthcare, hospitality and other specialist teams. Discuss your vacancy.',
            'Manchester': 'Recruit staff for your Manchester team, from office support to engineering and care. Discuss permanent appointments, temporary cover and your hiring timeframe.',
            'Birmingham': 'Find staff for Birmingham offices, operational sites and specialist teams. Permanent recruitment and temporary staffing tailored to your vacancy and working hours.',
            'Leeds': 'Build your Leeds team with permanent recruitment or temporary cover. Explore office support, engineering, healthcare and more with Clayton Miles.',
            'Edinburgh': 'Hiring in Edinburgh? Discuss permanent staff and temporary cover across business support, hospitality, care and other specialist recruitment services.'
        }
        page('locations/' + city.lower(), f'Recruitment Agency {city} | Clayton Miles', f'Recruitment Agency in {city}',
             descriptions[city],
             f'Permanent recruitment and temporary staffing for {city} employers. Find people for your business across our specialist sectors, with a search shaped around your role, working arrangements and timeframe.',
             body, faqs, f'Discuss your {city} vacancy', ('Locations', '/locations'), city=city)


if __name__ == '__main__':
    build()
