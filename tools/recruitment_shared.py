"""Shared static recruitment-page components."""


def recruitment_trust_strip():
    return '''<section class="admin-trust-strip" aria-label="Recruitment benefits">
        <ul class="home-container admin-trust-grid">
            <li><svg viewBox="0 0 24 24" aria-hidden="true"><use href="/images/lucide-icons.svg#credit-card"/></svg><div><strong>No upfront fees</strong><span>Pay upon successful placement</span></div></li>
            <li><svg viewBox="0 0 24 24" aria-hidden="true"><use href="/images/lucide-icons.svg#route"/></svg><div><strong>Nationwide</strong><span>London &amp; UK-wide</span></div></li>
            <li><svg viewBox="0 0 24 24" aria-hidden="true"><use href="/images/lucide-icons.svg#users"/></svg><div><strong>Permanent hires</strong><span>Specialists through to leaders</span></div></li>
        </ul>
    </section>'''


# Headings describe the recruitment goal; copy clarifies candidate introduction timing.
FINAL_CTAS = {
    'admin-recruitment': ('Find your next admin hire<br>within 48 hours.', 'Share the role, location, salary and systems your team uses. We aim to introduce suitable admin candidates within 48 hours, subject to the brief and candidate availability.'),
    'hr-recruitment': ('Find your next HR professional<br>within 48 hours.', 'Tell us about your workforce, HR responsibilities, salary and working arrangements. We aim to introduce suitable HR candidates within 48 hours, subject to the brief and candidate availability.'),
    'payroll-recruitment': ('Find your next payroll professional<br>within 48 hours.', 'Share your pay cycles, systems, processing responsibilities and work location. We aim to introduce suitable payroll candidates within 48 hours, subject to the brief and candidate availability.'),
    'document-controller-recruitment': ('Find your next document controller<br>within 48 hours.', 'Tell us about your project, document control systems, workflows and site requirements. We aim to introduce suitable document controllers within 48 hours, subject to the brief and candidate availability.'),
    'healthcare-recruitment': ('Find your next healthcare professional<br>within 48 hours.', 'Share the service, role, location and experience your team needs. We aim to introduce suitable healthcare candidates within 48 hours, subject to the brief and candidate availability. Required checks and start dates are agreed separately.'),
    'social-care-recruitment': ('Find your next social care hire<br>within 48 hours.', 'Tell us about your service, the people you support and your staffing requirements. We aim to introduce suitable social care candidates within 48 hours, subject to the brief and candidate availability. Required checks and start dates are agreed separately.'),
    'childrens-residential-care-recruitment': ('Find your next residential care hire<br>within 48 hours.', 'Share the home, care needs, role and experience your team requires. We aim to introduce suitable residential care candidates within 48 hours, subject to the brief and candidate availability. Required checks and start dates are agreed separately.'),
    'hospitality-recruitment': ('Find your next hospitality hire<br>within 48 hours.', 'Tell us about your venue, the role, working pattern and experience you need. We aim to introduce suitable hospitality candidates within 48 hours, subject to the brief and candidate availability.'),
    'engineering-recruitment': ('Meet your next engineering candidates<br>within 48 hours.', 'Share your technical requirements, systems, location and working arrangements. We aim to introduce suitable engineering candidates within 48 hours, subject to the brief and candidate availability.'),
    'logistics-transport-recruitment': ('Find your next logistics or transport hire<br>within 48 hours.', 'Share the role, location, shift and start date. We aim to introduce suitable logistics and transport candidates within 48 hours, subject to the brief and candidate availability.'),
    'automotive-recruitment': ('Find your next automotive hire<br>within 48 hours.', 'Tell us about your workshop, dealership or fleet vacancy and the experience you need. We aim to introduce suitable automotive candidates within 48 hours, subject to the brief and candidate availability.'),
    'art-gallery-recruitment': ('Find your next art or gallery hire<br>within 48 hours.', 'Share the organisation, appointment and specialist experience you need. We aim to introduce suitable art and gallery candidates within 48 hours, subject to the brief and candidate availability.'),
    'registered-manager-recruitment': ('Find your next Registered Manager<br>within 48 hours.', 'Get 20&ndash;30 tailored CVs for &pound;495. Contact candidates directly, with zero placement fees. We aim to deliver your shortlist within 48 hours, subject to your brief and candidate availability.')
}
