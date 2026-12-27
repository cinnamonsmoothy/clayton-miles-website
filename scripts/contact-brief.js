document.addEventListener('DOMContentLoaded', () => {
    const form = document.querySelector('#vacancy-brief');
    if (!form) return;

    const params = new URLSearchParams(window.location.search);
    const specialisms = {
        admin: 'Administration and office support',
        hr: 'Human resources',
        payroll: 'Payroll',
        'document-controller': 'Document control',
        'admin-hr': 'Administration and HR'
    };
    const sector = params.get('sector') || '';
    form.elements.specialism.value = (specialisms[sector] || sector).slice(0, 120);
    form.elements.location.value = (params.get('location') || '').slice(0, 160);

    form.addEventListener('submit', event => {
        event.preventDefault();
        if (!form.reportValidity()) return;

        const values = new FormData(form);
        const title = String(values.get('jobTitle')).trim();
        const location = String(values.get('location')).trim();
        const subject = `Permanent recruitment enquiry: ${title} - ${location}`;
        const body = [
            'Hello Clayton Miles,',
            'I would like to discuss a permanent vacancy.',
            '',
            `Job title: ${title}`,
            `Location / work base: ${location}`,
            `Specialism: ${values.get('specialism') || 'To discuss'}`,
            `Salary range: ${values.get('salary') || 'To discuss'}`,
            `Hiring timeframe: ${values.get('timeframe') || 'To discuss'}`,
            '',
            `Responsibilities, systems and working arrangements: ${values.get('details') || 'To discuss'}`
        ].join('\n');

        const channel = event.submitter?.dataset.channel || 'email';
        if (channel === 'whatsapp') {
            window.open(`https://wa.me/447355701322?text=${encodeURIComponent(body)}`, '_blank', 'noopener,noreferrer');
        } else {
            window.location.href = `mailto:zara@claytonmiles.cc?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
        }
    });
});
