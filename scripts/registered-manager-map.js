document.addEventListener('DOMContentLoaded', () => {
    const input = document.getElementById('rm-area-input');
    if (!input) return;
    const cities = `Aberdeen|57.15|-2.09
Armagh|54.35|-6.65
Bangor, Northern Ireland|54.66|-5.67
Bangor, Wales|53.23|-4.13
Bath|51.38|-2.36
Belfast|54.60|-5.93
Birmingham|52.49|-1.90
Bradford|53.80|-1.76
Brighton & Hove|50.83|-0.14
Bristol|51.45|-2.59
Cambridge|52.21|0.12
Canterbury|51.28|1.08
Cardiff|51.48|-3.18
Carlisle|54.89|-2.94
Chelmsford|51.74|0.47
Chester|53.19|-2.89
Chichester|50.84|-0.78
Colchester|51.89|0.90
Coventry|52.41|-1.51
Derby|52.92|-1.48
Derry / Londonderry|55.00|-7.32
Doncaster|53.52|-1.13
Dundee|56.46|-2.97
Dunfermline|56.07|-3.46
Durham|54.78|-1.58
Edinburgh|55.95|-3.19
Ely|52.40|0.26
Exeter|50.72|-3.53
Glasgow|55.86|-4.25
Gloucester|51.87|-2.24
Hereford|52.06|-2.72
Inverness|57.48|-4.22
Kingston upon Hull|53.75|-0.34
Lancaster|54.05|-2.80
Leeds|53.80|-1.55
Leicester|52.64|-1.14
Lichfield|52.68|-1.83
Lincoln|53.23|-0.54
Lisburn|54.51|-6.04
Liverpool|53.41|-2.98
London|51.51|-0.13
Manchester|53.48|-2.24
Milton Keynes|52.04|-0.76
Newcastle upon Tyne|54.98|-1.61
Newport|51.58|-3.00
Newry|54.18|-6.34
Norwich|52.63|1.30
Nottingham|52.95|-1.15
Oxford|51.75|-1.26
Perth|56.40|-3.43
Peterborough|52.57|-0.24
Plymouth|50.38|-4.14
Portsmouth|50.82|-1.09
Preston|53.76|-2.70
Ripon|54.14|-1.52
Salford|53.49|-2.29
Salisbury|51.07|-1.80
Sheffield|53.38|-1.47
Southampton|50.91|-1.40
Southend-on-Sea|51.54|0.71
St Albans|51.75|-0.34
St Asaph|53.26|-3.44
St Davids|51.88|-5.27
Stirling|56.12|-3.94
Stoke-on-Trent|53.00|-2.18
Sunderland|54.91|-1.38
Swansea|51.62|-3.94
Truro|50.26|-5.05
Wakefield|53.68|-1.50
Wells|51.21|-2.65
Westminster|51.50|-0.14
Winchester|51.06|-1.31
Wolverhampton|52.59|-2.13
Worcester|52.19|-2.22
Wrexham|53.05|-3.00
York|53.96|-1.08`.split('\n').map(row => {
        const [name, lat, lon] = row.split('|');
        return { name, lat: Number(lat), lon: Number(lon) };
    });
    const options = document.getElementById('rm-area-options');
    const search = document.getElementById('rm-area-search');
    const result = document.getElementById('rm-area-result');
    const svg = document.getElementById('rm-uk-map');
    const world = document.getElementById('rm-map-world');
    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
    const ns = 'http://www.w3.org/2000/svg';
    const project = (lon, lat) => [300 + ((lon + 8.6) * 49 - 255) * 31 / 49, 615 - (lat - 49.7) * 53];
    let matches = [], active = -1, currentView = [0, 0, 600, 650], animation;
    let mapLoaded = false, selectedCity, picker;
    // Animate a shared path per phase instead of hundreds of individual rings.
    const pulseGroups = new WeakMap();
    const majorCities = new Set(['London', 'Birmingham', 'Manchester', 'Newcastle upon Tyne', 'Norwich', 'Bristol', 'Plymouth', 'Cardiff', 'Belfast', 'Edinburgh', 'Glasgow', 'Aberdeen', 'Inverness', 'Leeds']);
    const drawLabels = city => {
        const labels = document.getElementById('rm-map-labels');
        labels.replaceChildren();
        const centre = city ? project(city.lon, city.lat) : null;
        const candidates = city ? [city, ...cities.filter(item => item !== city).sort((a, b) => Math.hypot(a.lon - city.lon, a.lat - city.lat) - Math.hypot(b.lon - city.lon, b.lat - city.lat))] : cities.filter(item => majorCities.has(item.name));
        const placed = [];
        candidates.forEach(item => {
            const [x, y] = project(item.lon, item.lat);
            if (centre && (Math.abs(x - centre[0]) > 70 || Math.abs(y - centre[1]) > 75)) return;
            const name = item.name.replace('Newcastle upon Tyne', 'Newcastle').replace('Brighton & Hove', 'Brighton').replace('Kingston upon Hull', 'Hull');
            const font = city ? 3.2 : 9;
            const rect = { x: x + (city ? 2 : 4), y: y - (city ? 2 : 4), w: name.length * font * .57, h: font * 1.4 };
            if (placed.some(other => rect.x < other.x + other.w + font && rect.x + rect.w + font > other.x && rect.y < other.y + other.h && rect.y + rect.h > other.y)) return;
            const text = document.createElementNS(ns, 'text');
            text.setAttribute('x', rect.x); text.setAttribute('y', rect.y); text.textContent = name;
            if (item === city) text.setAttribute('class', 'rm-map-selected-label');
            labels.append(text); placed.push(rect);
        });
    };
    const close = () => { options.hidden = true; input.setAttribute('aria-expanded', 'false'); input.removeAttribute('aria-activedescendant'); active = -1; };
    const zoom = target => {
        cancelAnimationFrame(animation);
        const start = currentView.slice(), started = performance.now();
        const frame = now => {
            const progress = reduceMotion.matches ? 1 : Math.min(1, (now - started) / 1000);
            const eased = 1 - Math.pow(1 - progress, 3);
            currentView = start.map((v, i) => v + (target[i] - v) * eased);
            svg.setAttribute('viewBox', currentView.join(' '));
            if (progress < 1) animation = requestAnimationFrame(frame);
        };
        animation = requestAnimationFrame(frame);
    };
    const addDot = (group, x, y, index, local = false) => {
        let phases = pulseGroups.get(group);
        if (!phases || !group.firstChild) {
            phases = Array.from({ length: 12 }, (_, phase) => {
                const ring = document.createElementNS(ns, 'path');
                ring.setAttribute('class', 'rm-dot-ring');
                ring.style.animationDelay = `${-phase * .15}s`;
                group.append(ring);
                return { ring, points: [] };
            });
            pulseGroups.set(group, phases);
        }
        const phase = phases[index % 12];
        const radius = local ? .65 : 1.5;
        phase.points.push(`M${x - radius},${y}a${radius},${radius} 0 1,0 ${radius * 2},0a${radius},${radius} 0 1,0 ${-radius * 2},0`);
        const circle = document.createElementNS(ns, 'circle');
        circle.setAttribute('cx', x); circle.setAttribute('cy', y);
        circle.setAttribute('r', local ? '.65' : '1.5');
        circle.setAttribute('class', 'rm-dot-core');
        group.append(circle);
    };
    const finishDots = group => {
        pulseGroups.get(group)?.forEach(({ ring, points }) => ring.setAttribute('d', points.join('')));
    };
    const showCity = (city, { focus = true } = {}) => {
        selectedCity = city;
        const [x, y] = project(city.lon, city.lat);
        if (mapLoaded) {
            svg.classList.add('rm-map-zoomed');
            drawLabels(city);
            zoom([x - 62, y - 67.1667, 124, 134.3334]);
            const localDots = document.getElementById('rm-map-local-dots');
            localDots.replaceChildren();
            for (let i = 0; i < 60; i++) {
                const angle = i * 2.39996, radius = 10 + Math.sqrt(i) * 6;
                addDot(localDots, x + Math.cos(angle) * radius, y + Math.sin(angle) * radius, i, true);
            }
            finishDots(localDots);
            const focus = document.getElementById('rm-map-focus');
            focus.hidden = false; focus.removeAttribute('hidden'); focus.setAttribute('cx', x); focus.setAttribute('cy', y);
        }
        input.value = city.name; close(); search.hidden = true; result.hidden = false;
        document.getElementById('rm-area-name').textContent = city.name;
        document.getElementById('rm-map-caption').textContent = city.name;
        document.getElementById('rm-map-reset').hidden = false;
        picker?.sync(city.name);
        if (focus) document.getElementById('rm-area-whatsapp').focus({ preventScroll: true });
    };
    const render = () => {
        const term = input.value.trim().toLowerCase();
        matches = cities.filter(city => city.name.toLowerCase().includes(term)).sort((a, b) => Number(b.name.toLowerCase().startsWith(term)) - Number(a.name.toLowerCase().startsWith(term))).slice(0, 8);
        options.replaceChildren(); active = -1; input.removeAttribute('aria-activedescendant');
        matches.forEach((city, i) => {
            const li = document.createElement('li'); li.id = `rm-city-${i}`; li.setAttribute('role', 'option'); li.setAttribute('aria-selected', 'false'); li.textContent = city.name;
            li.addEventListener('pointerdown', event => event.preventDefault());
            li.addEventListener('click', () => showCity(city)); options.append(li);
        });
        options.hidden = matches.length === 0; input.setAttribute('aria-expanded', String(matches.length > 0));
        document.getElementById('rm-area-hint').textContent = matches.length ? 'Choose a UK city to explore your area.' : 'Try your nearest city, or contact us on WhatsApp for another area.';
    };
    input.addEventListener('input', render); input.addEventListener('focus', render);
    input.addEventListener('blur', close);
    input.addEventListener('keydown', event => {
        if (event.key === 'Escape') { close(); return; }
        if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
            event.preventDefault(); if (options.hidden) render(); if (!matches.length) return;
            active = (active + (event.key === 'ArrowDown' ? 1 : -1) + matches.length) % matches.length;
            [...options.children].forEach((li, i) => li.setAttribute('aria-selected', String(i === active)));
            input.setAttribute('aria-activedescendant', `rm-city-${active}`);
            options.children[active].scrollIntoView({ block: 'nearest' });
        }
        if (event.key === 'Enter') {
            event.preventDefault();
            const exact = cities.find(city => city.name.toLowerCase() === input.value.trim().toLowerCase());
            if (active >= 0) showCity(matches[active]); else if (exact) showCity(exact); else if (matches.length === 1) showCity(matches[0]);
        }
    });
    const resetMap = () => {
        picker?.sync('');
        svg.classList.remove('rm-map-zoomed');
        drawLabels();
        zoom([0, 0, 600, 650]); document.getElementById('rm-map-local-dots').replaceChildren();
        document.getElementById('rm-map-focus').setAttribute('hidden', ''); document.getElementById('rm-map-caption').textContent = 'United Kingdom'; document.getElementById('rm-map-reset').hidden = true;
    };
    document.getElementById('rm-map-reset').addEventListener('click', resetMap);
    if (window.createMobileMapPicker) {
        picker = window.createMobileMapPicker({
            panel: document.querySelector('.rm-area-map'),
            label: 'Choose a UK city',
            placeholder: 'View the whole UK',
            items: cities.map(city => ({ value: city.name, label: city.name })),
            onSelect: value => {
                const city = cities.find(item => item.name === value);
                if (city) showCity(city, { focus: false });
                else {
                    selectedCity = null; resetMap(); result.hidden = true;
                    search.hidden = false; input.value = '';
                }
            }
        });
    }
    document.getElementById('rm-area-reset').addEventListener('click', () => {
        selectedCity = null; resetMap(); result.hidden = true; search.hidden = false; input.value = ''; input.focus();
    });
        const dots = document.getElementById('rm-map-dots');
        cities.forEach((city, index) => {
            const [x, y] = project(city.lon, city.lat);
            for (let j = 0; j < 12; j++) {
                const angle = index + j * 2.39996;
                const radius = Math.sqrt(j) * 5;
                addDot(dots, x + Math.cos(angle) * radius, y + Math.sin(angle) * radius, index + j);
            }
        });
        finishDots(dots);
        // No continuous SVG painting while visitors are elsewhere on the page.
        let mapVisible = false;
        const updateMotion = () => svg.classList.toggle('rm-map-active', mapVisible && !document.hidden && !reduceMotion.matches);
        if ('IntersectionObserver' in window) {
            const observer = new IntersectionObserver(entries => {
                mapVisible = entries[0].isIntersecting;
                updateMotion();
            });
            observer.observe(svg);
        } else {
            mapVisible = true;
        }
        document.addEventListener('visibilitychange', updateMotion);
        reduceMotion.addEventListener('change', updateMotion);
        updateMotion();
        world.setAttribute('aria-hidden', 'true'); mapLoaded = true;
        drawLabels();
        if (selectedCity) showCity(selectedCity, { focus: false });
});
