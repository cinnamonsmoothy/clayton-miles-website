// Progressive enhancement: keep mobile controls beside the map they update.
// Original lists remain available when JavaScript is unavailable.
(() => {
    let nextId = 0;
    window.createMobileMapPicker = ({ panel, items, label, placeholder, onSelect }) => {
        const wrapper = document.createElement('div');
        wrapper.className = 'mobile-map-picker';
        const caption = document.createElement('label');
        const select = document.createElement('select');
        select.id = `mobile-map-location-${++nextId}`;
        caption.htmlFor = select.id;
        caption.textContent = label;
        if (placeholder) select.add(new Option(placeholder, ''));
        items.forEach(item => select.add(new Option(item.label, item.value)));
        const detail = document.createElement('p');
        detail.className = 'mobile-map-picker-detail';
        const link = document.createElement('a');
        link.className = 'mobile-map-picker-link';
        link.hidden = true;
        wrapper.append(caption, select, detail, link);
        panel.prepend(wrapper);
        select.addEventListener('change', () => onSelect(select.value));
        const sync = value => {
            select.value = value;
            const item = items.find(option => option.value === value);
            detail.textContent = item?.detail || '';
            detail.hidden = !detail.textContent;
            link.hidden = !item?.href;
            if (item?.href) {
                link.href = item.href;
                link.textContent = `View ${item.label} hiring guide`;
            }
        };
        sync(placeholder ? '' : items[0]?.value);
        return { sync };
    };
})();
