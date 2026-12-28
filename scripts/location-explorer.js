document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.local-city-explorer').forEach(section => {
        const controls = [...section.querySelectorAll('[data-local-area]')];
        let picker;
        const select = control => {
            controls.forEach(item => item.setAttribute('aria-pressed', String(item.dataset.localArea === control.dataset.localArea)));
            section.querySelector('[data-local-area-label]').textContent = control.dataset.areaName;
            picker?.sync(control.dataset.localArea);
        };
        controls.forEach(control => {
            control.addEventListener('pointerenter', () => select(control));
            control.addEventListener('focus', () => select(control));
            control.addEventListener('click', () => select(control));
            if (control.tagName.toLowerCase() === 'path') {
                control.addEventListener('keydown', event => {
                    if (event.key === 'Enter' || event.key === ' ') {
                        event.preventDefault();
                        select(control);
                    }
                });
            }
        });
        if (window.createMobileMapPicker) {
            const buttons = [...section.querySelectorAll('.local-area-picker button')];
            picker = window.createMobileMapPicker({
                panel: section.querySelector('.local-city-map-column'),
                label: 'Choose a local area',
                placeholder: 'Select an area on this map',
                items: buttons.map(button => ({ value: button.dataset.localArea, label: button.dataset.areaName })),
                onSelect: value => {
                    const button = buttons.find(item => item.dataset.localArea === value);
                    if (button) select(button);
                }
            });
            section.classList.add('has-mobile-map-picker');
        }
    });
    document.querySelectorAll('.location-explorer').forEach(section => {
        const links = [...section.querySelectorAll('[data-location-city]')];
        const shapes = [...section.querySelectorAll('[data-location-region]')];
        let picker;
        const select = link => {
            links.forEach(item => item.classList.toggle('is-active', item.dataset.locationCity === link.dataset.locationCity));
            shapes.forEach(shape => shape.classList.toggle('is-active', shape.dataset.locationRegion === link.dataset.region));
            section.querySelector('[data-location-name]').textContent = link.dataset.locationCity;
            section.querySelector('[data-location-description]').textContent = link.dataset.description;
            picker?.sync(link.dataset.locationCity);
        };
        links.forEach(link => {
            link.addEventListener('pointerenter', () => select(link));
            link.addEventListener('focus', () => select(link));
        });
        if (window.createMobileMapPicker) {
            const cities = [...section.querySelectorAll('.location-city-list [data-location-city]')];
            picker = window.createMobileMapPicker({
                panel: section.querySelector('.location-map-panel'),
                label: 'Choose a city',
                items: cities.map(link => ({ value: link.dataset.locationCity, label: link.dataset.locationCity, href: link.getAttribute('href') })),
                onSelect: value => select(cities.find(link => link.dataset.locationCity === value))
            });
            section.classList.add('has-mobile-map-picker');
        }
        select(links.find(link => link.hasAttribute('aria-current')) || links[0]);
    });
});
