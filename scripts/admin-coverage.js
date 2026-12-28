document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.admin-coverage-section').forEach(section => {
    const buttons = [...section.querySelectorAll('[data-region]')];
    const shapes = [...section.querySelectorAll('[data-map-region]')];
    const label = section.querySelector('#admin-map-region-label');
    let picker;
    const select = button => {
        const region = button.dataset.region;
        buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
        shapes.forEach(shape => shape.classList.toggle('is-active', shape.dataset.mapRegion === region));
        label.textContent = button.querySelector('strong').textContent;
        picker?.sync(region);
    };
    buttons.forEach(button => {
        button.addEventListener('pointerenter', () => select(button));
        button.addEventListener('focus', () => select(button));
        button.addEventListener('click', () => select(button));
    });
    if (window.createMobileMapPicker) {
        picker = window.createMobileMapPicker({
            panel: section.querySelector('.admin-coverage-map'),
            label: 'Choose a UK region',
            items: buttons.map(button => ({
                value: button.dataset.region,
                label: button.querySelector('strong').textContent,
                detail: button.querySelector('span').textContent
            })),
            onSelect: value => select(buttons.find(button => button.dataset.region === value))
        });
        section.classList.add('has-mobile-map-picker');
        select(buttons.find(button => button.getAttribute('aria-pressed') === 'true') || buttons[0]);
    }
    });
});
