"""Shared static, accessible service-area explorer for location pages."""
from html import escape
from pathlib import Path
import re
import json
from admin_page_content import REGIONS

CITY_MAP = [
    ('London', 'south-east', -0.1276, 51.5072, 'Permanent and temporary recruitment across our specialist sectors in London.', 'Central, North, South, East and West London; Hounslow, Feltham and the Heathrow corridor.'),
    ('Manchester', 'north-west', -2.2426, 53.4808, 'Permanent hires and temporary staffing for Greater Manchester employers.', 'Manchester city centre, Salford, Trafford and Stockport.'),
    ('Birmingham', 'midlands', -1.8904, 52.4862, 'Recruitment across our specialist sectors in Birmingham and the West Midlands.', 'Birmingham, Solihull, West Bromwich, Walsall and Dudley.'),
    ('Leeds', 'yorkshire', -1.5491, 53.8008, 'Permanent and temporary staffing for Leeds and West Yorkshire employers.', 'Leeds, Bradford, Wakefield and wider West Yorkshire.'),
    ('Edinburgh', 'scotland', -3.1883, 55.9533, 'Specialist recruitment for permanent vacancies and temporary requirements in Edinburgh.', 'Edinburgh city centre, Leith, Midlothian and nearby work locations.')
]


def project(lon, lat):
    return (300 + ((lon + 8.6) * 49 - 255) * 31 / 49, 615 - (lat - 49.7) * 53)


def location_explorer(city=None):
    if city:
        return local_city_explorer(city)
    source = (Path(__file__).resolve().parents[1] / 'pages/registered-manager-recruitment.html').read_text(encoding='utf-8')
    tag = re.search(r'<path\b[^>]*\bid="rm-map-clip-path"[^>]*>', source).group(0)
    outline = re.search(r'\bd="([^"]+)"', tag).group(1)
    selected = next(item for item in CITY_MAP if item[0] == (city or 'London'))
    shapes = ''.join(f'<polygon data-location-region="{slug}" class="{"is-active" if slug == selected[1] else ""}" points="' + ' '.join(f'{x:.2f},{y:.2f}' for x,y in (project(*point) for point in points)) + '"/>' for slug, _, _, points in REGIONS)
    links, markers = '', ''
    for name, region, lon, lat, detail, areas in CITY_MAP:
        x, y = project(lon, lat)
        current = ' aria-current="page"' if city == name else ''
        links += f'<a class="location-city-link" href="/locations/{name.lower()}" data-location-city="{name}" data-region="{region}" data-description="{escape(detail, quote=True)}"{current}><strong>{name}</strong><span>{areas}</span></a>'
        markers += f'<a href="/locations/{name.lower()}" data-location-city="{name}" data-region="{region}" data-description="{escape(detail, quote=True)}" aria-label="Recruitment in {name}"><circle cx="{x:.2f}" cy="{y:.2f}" r="7"/><text x="{x+13:.2f}" y="{y+5:.2f}">{name}</text></a>'
    title = f'Recruiting in {city}. Connected across the UK.' if city else 'Where does your next hire need to be?'
    intro = (f'We accept permanent and temporary recruitment enquiries in {city} and across the UK. Explore the city guides below, or tell us the postcode and working arrangements for your vacancy.' if city else 'Explore our city hiring guides. We also recruit beyond these locations throughout England, Scotland, Wales and Northern Ireland.')
    return f'''<section class="home-section location-explorer" id="coverage"><div class="home-container location-explorer-grid">
        <div><div class="section-heading"><h2>{title}</h2></div><p class="seo-section-copy">{intro}</p><p class="location-map-hint">Hover or focus to explore. Select a city to read its hiring guide.</p><nav class="location-city-list" aria-label="City recruitment guides">{links}</nav><p class="location-service-note">These are service areas, not branch offices. Your recruitment is coordinated directly with our team.</p></div>
        <div class="location-map-panel"><svg viewBox="0 0 600 650" role="group" aria-label="Interactive UK recruitment service-area map"><defs><path id="location-outline" d="{outline}"/><clipPath id="location-clip"><use href="#location-outline"/></clipPath></defs><use href="#location-outline" class="admin-map-land"/><g clip-path="url(#location-clip)" class="admin-map-regions">{shapes}</g><g class="location-city-markers">{markers}</g></svg><div class="location-map-detail" aria-live="polite"><strong data-location-name>{selected[0]}</strong><p data-location-description>{selected[4]}</p></div><p class="location-map-hint">Illustrative regional coverage; markers indicate cities, not offices.</p></div>
    </div></section>'''


LOCAL_CONTEXT = {
    'London': ('London boroughs and the City', 'We support recruitment across all 32 London boroughs and the City of London. That includes major employment areas such as the West End, the City, Canary Wharf, Stratford, Croydon, Wembley, Hounslow, Feltham and Heathrow. Select a borough to explore our coverage.'),
    'Manchester': ('Greater Manchester boroughs', 'We support employers across all ten Greater Manchester boroughs. Our coverage includes the city centre, Ancoats, the Northern Quarter, Spinningfields, Didsbury, Wythenshawe, Salford Quays, MediaCity and Trafford Park, alongside the surrounding towns.'),
    'Birmingham': ('Birmingham neighbourhoods and areas', 'We support employers across Birmingham, including the city centre, Digbeth, the Jewellery Quarter, Edgbaston, Aston, Erdington, Harborne, Selly Oak, Moseley, Kings Heath and Sutton Coldfield. For the wider West Midlands, we also accept enquiries from Solihull, Sandwell, Dudley, Walsall, Wolverhampton and Coventry.'),
    'Leeds': ('Leeds neighbourhoods and surrounding towns', 'We support employers across Leeds city centre, Holbeck, Headingley, Chapel Allerton, Roundhay, Kirkstall, Horsforth, Pudsey, Morley, Garforth, Rothwell, Otley and Wetherby. We also accept recruitment enquiries from Bradford, Wakefield, Kirklees and Calderdale across wider West Yorkshire.'),
    'Edinburgh': ('Edinburgh neighbourhoods and local areas', 'We support employers across the Old Town, New Town, Leith, Stockbridge, Haymarket, Gorgie, Dalry, Morningside, Newington, Corstorphine, South Gyle, Portobello and surrounding Edinburgh areas. We also accept enquiries from Midlothian, East Lothian and West Lothian.')
}


def local_city_explorer(city):
    paths = json.loads((Path(__file__).resolve().parent / 'data/city-map-paths.json').read_text(encoding='utf-8'))[city]
    label, context = LOCAL_CONTEXT[city]
    buttons, shapes = '', ''
    for i, area in enumerate(paths):
        name = escape(area['name'], quote=True)
        buttons += f'<button type="button" data-local-area="{i}" data-area-name="{name}" aria-pressed="false">{escape(area["name"])}</button>'
        shapes += f'<path d="{area["path"]}" data-local-area="{i}" data-area-name="{name}" role="button" tabindex="0" aria-label="Explore {name} recruitment coverage" aria-pressed="false"><title>{escape(area["name"])}</title></path>'
    return f'''<section class="home-section local-city-explorer" id="coverage"><div class="home-container local-city-grid">
        <div class="local-city-copy"><div class="section-heading"><h2>Recruitment across {city}.</h2></div><p class="seo-section-copy">{context}</p><h3>{label}</h3><p class="location-map-hint">Hover, focus or select an area to highlight it on the map.</p><div class="local-area-picker" role="group" aria-label="{city} recruitment service areas">{buttons}</div><p class="location-service-note">Permanent recruitment and temporary staffing across our specialist sectors. Tell us your work postcode, role and required start date so we can agree the search.</p></div>
        <div class="local-city-map-column"><div class="local-city-map"><svg viewBox="0 0 600 500" role="group" aria-label="Interactive {city} service-area map"><g>{shapes}</g></svg></div><div class="local-city-caption" aria-live="polite"><strong data-local-area-label>{city}</strong><p>Our service areas in and around {city}. These indicate coverage, not office locations.</p></div><details class="local-map-credit"><summary>Map information and attribution</summary><p>Generalised 2013 boundaries illustrate local areas and may differ from current wards. Contains Ordnance Survey, Office of National Statistics, National Records Scotland and LPS Intellectual Property data &copy; Crown copyright and database right [2016]. <a href="https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/">Open Government Licence v3</a>; OS data covered by OS OpenData Licence. <a href="https://github.com/martinjc/UK-GeoJSON">Boundary source</a>.</p></details></div>
    </div></section>'''
