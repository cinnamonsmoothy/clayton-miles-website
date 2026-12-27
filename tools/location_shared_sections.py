"""Reuse the homepage components and admin timeline on location pages."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def homepage_section(class_name):
    source = (ROOT / 'index.html').read_text(encoding='utf-8')
    markup = re.search(r'<section class="home-section ' + class_name + r'".*?</section>', source, re.S).group(0)
    markup = markup.replace(' reveal', '')
    markup = re.sub(r'(href|src)="(?!/|https?:|#)([^"]+)"', r'\1="/\2"', markup)
    return markup


def sectors(city=None):
    markup = homepage_section('sectors-section')
    if city:
        markup = markup.replace('Sectors we serve.', f'Sectors we recruit for in {city}.')
    markup = markup.replace('</div>\n            \n            </div>', '</div>\n            </div>')
    pos = markup.rfind('</div>')
    markup = markup[:pos] + '<p class="location-specialist-links">Also explore <a href="/hr-recruitment">HR recruitment</a>, <a href="/payroll-recruitment">payroll recruitment</a> and <a href="/document-controller-recruitment">document controller recruitment</a>.</p>' + markup[pos:]
    return markup


def service_routes(city=None):
    markup = homepage_section('service-routes-section')
    hire = '/contact.html?type=hire' + (f'&amp;location={city}' if city else '')
    markup = markup.replace('<button class="route-action" type="button" data-contact-modal="hire">', f'<a class="route-action" href="{hire}">')
    markup = markup.replace('<button class="route-action" type="button" data-contact-modal="find">', '<a class="route-action" href="/vacancies.html">')
    return markup.replace('</button>', '</a>')


def recruitment_steps(city):
    return f'''<section class="admin-process-banner location-process" aria-labelledby="location-process-title"><div class="home-container admin-process-grid">
        <div class="section-heading admin-process-heading"><h2 id="location-process-title">Recruitment in {city}, made simple.</h2></div>
        <ol class="admin-process-timeline">
            <li><span class="admin-process-number" aria-hidden="true">1</span><div><h3>Tell us who your team needs.</h3><p>Share the role, work location, pay or salary range and required experience. Tell us whether you need a permanent hire or temporary cover, including dates and working hours.</p></div></li>
            <li><span class="admin-process-number" aria-hidden="true">2</span><div><h3>Meet relevant candidates.</h3><p>We agree the search, timeframe and terms, then discuss experience, availability and practical requirements with candidates before making introductions.</p></div></li>
            <li><span class="admin-process-number" aria-hidden="true">3</span><div><h3>Choose the right person.</h3><p>We coordinate interviews, feedback and the next steps. For permanent hires, we discuss offers and start dates; for temporary staff, we confirm assignment arrangements.</p></div></li>
        </ol>
    </div></section>'''
