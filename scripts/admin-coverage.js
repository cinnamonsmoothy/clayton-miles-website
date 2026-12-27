document.addEventListener('DOMContentLoaded', () => {
    const section = document.querySelector('.admin-coverage-section');
    if (!section) return;
    const buttons = [...section.querySelectorAll('[data-region]')];
    const shapes = [...section.querySelectorAll('[data-map-region]')];
    const label = section.querySelector('#admin-map-region-label');
    const select = button => {
        const region = button.dataset.region;
        buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
        shapes.forEach(shape => shape.classList.toggle('is-active', shape.dataset.mapRegion === region));
        label.textContent = button.querySelector('strong').textContent;
    };
    buttons.forEach(button => {
        button.addEventListener('pointerenter', () => select(button));
        button.addEventListener('focus', () => select(button));
        button.addEventListener('click', () => select(button));
    });
});
