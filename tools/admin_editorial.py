"""Individually authored admin-hub copy; shared specialist templates stay stable."""
import re

FAQS = [
    ('How much does an admin recruitment agency charge?', 'For permanent hires, we confirm the placement fee and terms before starting, with no upfront search fee and payment upon successful placement. For temporary admin staff, we discuss the assignment, hours and duration and confirm the applicable rates and billing arrangements. Ask us for a quote for your vacancy.'),
    ('Can you provide temporary admin staff as well as permanent hires?', 'Yes. We support permanent admin recruitment and temporary cover for absences, workload peaks and projects. Tell us the expected duration, working hours, start date and tasks that cannot wait. We discuss candidate availability and the handover or training needed before agreeing an assignment.'),
    ('How quickly can you introduce administrative candidates?', 'We aim to introduce suitable candidates within 48 hours for many admin vacancies. Immediate temporary cover depends on who is available for the location, hours and systems involved. For permanent appointments, interviews and notice periods affect the start date. Let us know your deadline so we can discuss what is realistic.'),
    ('Can you find someone who already knows our office systems?', 'Tell us which software the person will use and what they must be able to do in it. That might mean Excel reporting, Outlook diary management, CRM updates, order processing or appointment booking. We discuss candidates\' hands-on use of relevant systems and distinguish essential experience from software you can teach. We do not treat a software name on a CV as proof of proficiency.'),
    ('Should we hire an administrator, an office manager or an executive assistant?', 'An administrator usually owns tasks and records within a workflow. An office manager may also take responsibility for suppliers, facilities, budgets and office procedures. An executive assistant supports senior decision-makers through diary judgement, meeting preparation and confidential communication. We help you position the vacancy around the work involved, rather than use a senior title for a different remit.'),
    ('Do you recruit medical, legal and other specialist administrators?', 'Yes. We cover medical and care administration, legal support, construction, education and other office functions. A patient-facing reception role, conveyancing support position and site administration job require different vocabulary, records and working routines. We establish the relevant sector experience and any safeguarding, confidentiality or pre-employment requirements with you.'),
    ('Can you help us replace a standalone administrator or build an office team?', 'Yes. For a standalone appointment, we discuss what the person must handle independently and who will cover reception, leave and urgent work. For several hires, we separate shared duties from specialist responsibilities so the vacancies complement each other. That helps avoid recruiting multiple people against the same unclear job description.'),
    ('Do you recruit admin staff nationwide, including hybrid roles?', 'We recruit across England, Scotland, Wales and Northern Ireland. Office attendance, commuting distance, opening hours and travel between sites matter for admin appointments. For hybrid vacancies, we explain the actual days on site and any initial office-based training; hybrid does not automatically mean fully remote.'),
    ('What should we send you to get an admin search started?', 'A job description is useful if you have one, but a conversation is enough to begin. Tell us what is falling behind, who the person will support, the salary or temporary budget, hours, location and ideal start date. We turn that into a vacancy candidates can understand and discuss the next steps with you.'),
    ('What happens if a permanent candidate leaves shortly after starting?', 'Contact us to discuss replacement support under your agreed placement terms. The replacement guarantee has an agreed period and conditions, which we confirm before starting the search. Temporary assignment changes are handled under the separate terms agreed for that assignment.')
]


def improve_admin_body(body):
    def swap(pattern, replacement):
        nonlocal body
        body, count = re.subn(pattern, lambda _: replacement, body, count=1, flags=re.S)
        if count != 1:
            raise ValueError('Admin editorial section not found: ' + pattern)

    swap(r'<div class="logistics-intro-copy">.*?</div>', '''<div class="logistics-intro-copy">
        <h2>Admin recruitment that gets the work moving again.</h2>
        <p class="logistics-intro-lead">When orders sit unprocessed, calls go unanswered or managers spend the day chasing paperwork, an admin vacancy becomes everyone&rsquo;s problem.</p>
        <p>Clayton Miles is an admin recruitment agency helping UK employers hire the people who keep information, customers and colleagues connected. We recruit administrators, receptionists, office managers, PAs and executive assistants for permanent roles and temporary assignments.</p>
        <p>The right appointment depends on where the pressure sits. A sales administrator needs to keep orders and customer records accurate when volumes rise. A receptionist has to manage interruptions without losing track of visitors or appointments. An executive assistant needs the judgement to protect a director&rsquo;s time and handle sensitive correspondence.</p>
        <p>Our office support recruitment covers the practical detail behind those responsibilities: shared inboxes, Microsoft 365, Excel, CRM records, booking systems and the handovers between teams. We discuss what candidates have actually done, including the volume of work they handled and the decisions they made without supervision.</p>
        <p>For permanent admin recruitment, the aim is an appointment that gives your team dependable support as the business develops. For temporary cover, we concentrate on availability, the tasks that need immediate attention and how quickly someone can take over with the handover you can provide.</p>
        <p>Our business support recruitment service also connects you with dedicated <a href="/hr-recruitment">HR recruitment</a>, <a href="/payroll-recruitment">payroll recruitment</a> and <a href="/document-controller-recruitment">document controller recruitment</a> for responsibilities that need their own specialist search.</p>
        <div class="logistics-specialisms"><span>Admin recruitment</span><span>Temporary admin cover</span><span>Office support</span><span>Executive assistants</span><span>Business support</span></div>
    </div>''')
    swap(r'<p class="seo-section-copy">Office support recruitment.*?</p>', '<p class="seo-section-copy">From an entry-level administrator learning your procedures to an office manager taking ownership of the workplace, each appointment carries different responsibilities. We recruit across the functions below, including specialist departments where terminology, records and customer contact shape the working day.</p>')
    body = body.replace('Specialist admin recruitment across every business function', 'Admin and office support roles we recruit for')
    # Keep role anchors and lists intact while making each function useful to employers.
    descriptions = {
        'Medical Admin': 'Appointment books, patient enquiries, referrals and clinical correspondence need accuracy and discretion, even when reception is busy.',
        'Care Admin': 'Rotas, visit schedules and care records need to stay aligned when availability changes. Coordination roles also demand calm communication with staff and service users.',
        'Office Support': 'Reception, suppliers, shared inboxes and everyday office requests need clear ownership. We separate task support from responsibility for running the workplace.',
        'Legal Admin': 'Matter files, document preparation and client communication follow practice-specific procedures. Secretarial support and conveyancing administration have distinct workloads.',
        'Construction Admin': 'Site records, project correspondence, tender deadlines and supplier paperwork call for organised support that can keep pace with delivery teams.',
        'Sales Admin': 'Quotes, purchase orders, CRM updates and delivery enquiries connect sales promises with operations. Accurate processing matters as much as a helpful phone manner.',
        'Executive Support': 'Complex diaries, travel, meeting papers and confidential correspondence require judgement about priorities, access and when to escalate.',
        'Education Admin': 'Admissions, attendance, parent communication and examination deadlines create different pressures across the academic year, with safeguarding procedures relevant to the setting.'
    }
    for title, description in descriptions.items():
        body = body.replace(f'<h3>{title}</h3><ul>', f'<h3>{title}</h3><p>{description}</p><ul>')
    pairs = [
        ('A vacancy competing with your daily workload', 'A recruiter handling candidate search and follow-up'),
        ('CVs with similar titles but different responsibilities', 'Conversations about workloads, systems and actual duties'),
        ('Late surprises about hours or office attendance', 'Working patterns and travel discussed before introductions'),
        ('Chasing temporary availability yourself', 'Availability and assignment requirements discussed together'),
        ('Coordinating diaries and waiting for feedback', 'Support with interviews, feedback and offer communication'),
        ('Finding time to run a permanent search', 'No upfront search fee; pay upon successful placement')
    ]
    rows = ''.join(f'<tr><td><span aria-hidden="true">&minus;</span>{left}</td><td><span aria-hidden="true">&#10003;</span>{right}</td></tr>' for left, right in pairs)
    swap(r'<p class="seo-section-copy">Working with an office recruitment agency.*?</p>', '<p class="seo-section-copy">You still need to run the office while you recruit for it. Our admin recruitment service takes on candidate conversations and recruitment coordination, so your time goes into meeting suitable people and choosing who joins your team.</p>')
    swap(r'<tbody>.*?</tbody>', '<tbody>' + rows + '</tbody>')
    body = body.replace('Spend less time recruiting. More time running your business.', 'Keep the office running while we handle the search.')
    swap(r'<p class="admin-comparison-note">.*?</p>', '<p class="admin-comparison-note">We aim to introduce suitable admin candidates within 48 hours, subject to the vacancy and availability. An introduction is separate from an agreed start date. Temporary rates and assignment terms are confirmed separately from permanent placement fees.</p><div class="contact-actions"><a class="button button-dark" href="/contact.html?type=hire&amp;sector=admin">Tell us where you need admin support</a></div>')
    body = body.replace('Helping employers find the admin support they need.', 'Medical reception recruitment: an employer&rsquo;s experience.')
    body = body.replace('Admin recruitment made simple.', 'From an admin vacancy to an agreed start date.')
    swap(r'<h3>Tell us who your team needs\.</h3><p>.*?</p>', '<h3>We turn the workload into a clear vacancy.</h3><p>We talk through the tasks falling behind, the people your new hire will support and what they must handle independently. We agree the pay, hours and office attendance, and whether you need permanent support or temporary cover.</p>')
    swap(r'<h3>Meet a focused shortlist\.</h3><p>.*?</p>', '<h3>We speak with relevant admin candidates.</h3><p>We discuss their previous responsibilities, software use and customer or colleague contact. Before introducing people, we cover availability and the working arrangements that could otherwise hold up your hire.</p>')
    swap(r'<h3>Interview\. Choose your next hire\.</h3><p>.*?</p>', '<h3>We coordinate the appointment.</h3><p>We arrange interviews, gather feedback and help communicate the offer and proposed start date. For a temporary assignment, we confirm the agreed hours and duration. Permanent placement fees are payable upon successful placement under your agreed terms.</p>')
    swap(r'<p class="seo-section-copy">From small independent businesses.*?</p>', '<p class="seo-section-copy">Our UK-wide admin staffing agency recruits for head offices, local branches, practices and operational sites. Reception cover may depend on an early opening time; a sales administrator may need to work alongside a warehouse; an EA may split time between offices. We make the actual work base, commuting requirements and hybrid arrangements clear to candidates, including any initial training on site.</p>')
    return body
