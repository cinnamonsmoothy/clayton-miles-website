document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.local-city-explorer').forEach(section => {
        const controls = [...section.querySelectorAll('[data-local-area]')];
        const select = control => {
            controls.forEach(item => item.setAttribute('aria-pressed', String(item.dataset.localArea === control.dataset.localArea)));
            section.querySelector('[data-local-area-label]').textContent = control.dataset.areaName;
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
    });
    document.querySelectorAll('.location-explorer').forEach(section => {
        const links = [...section.querySelectorAll('[data-location-city]')];
        const shapes = [...section.querySelectorAll('[data-location-region]')];
        const select = link => {
            links.forEach(item => item.classList.toggle('is-active', item.dataset.locationCity === link.dataset.locationCity));
            shapes.forEach(shape => shape.classList.toggle('is-active', shape.dataset.locationRegion === link.dataset.region));
            section.querySelector('[data-location-name]').textContent = link.dataset.locationCity;
            section.querySelector('[data-location-description]').textContent = link.dataset.description;
        };
        links.forEach(link => {
            link.addEventListener('pointerenter', () => select(link));
            link.addEventListener('focus', () => select(link));
        });
        select(links.find(link => link.hasAttribute('aria-current')) || links[0]);
    });
});
