document.addEventListener('DOMContentLoaded', () => {
    const headerMessage = document.querySelector('site-header .employer-banner-mobile');
    if (headerMessage) {
        headerMessage.innerHTML = '<strong>Need a registered manager?</strong> Call <a href="tel:+447355701322">07355 701322</a> to speak to our friendly team.';
    }
    const faqItems = document.querySelectorAll('#faqs details');
    faqItems.forEach(item => {
        item.addEventListener('toggle', () => {
            if (item.open) faqItems.forEach(other => { if (other !== item) other.open = false; });
        });
    });
    const contactModal = document.getElementById('rm-contact-modal');
    if (contactModal) {
        let trigger = null;
        let background = [];
        const closeModal = () => {
            if (contactModal.hidden) return;
            contactModal.classList.remove('is-open');
            contactModal.hidden = true;
            document.body.classList.remove('modal-open');
            background.forEach(({ element, inert }) => { element.inert = inert; });
            trigger?.focus({ preventScroll: true });
        };
        document.querySelectorAll('[data-rm-contact]').forEach(button => {
            button.addEventListener('click', () => {
                trigger = button;
                const question = button.dataset.rmContact === 'question';
                const area = document.getElementById('rm-area-name')?.textContent.trim();
                const message = question
                    ? "Hello Clayton Miles, I have a question about your £495 Registered Manager CV package.\n\nMy question: "
                    : `Hello Clayton Miles, I'm interested in your £495 package of 20–30 Registered Manager CVs with phone numbers for a children's home${area ? ` in ${area}` : ''}.\n\nHome postcode / area: ${area || ''}\nSearch radius: \nSalary: \nQualifications and experience required: \n\nPlease let me know the next steps.`;
                document.getElementById('rm-contact-title').textContent = question ? 'Talk to our team.' : 'Get your Registered Manager CVs.';
                document.getElementById('rm-contact-description').textContent = question ? 'Ask your question on WhatsApp or email. Our team will help.' : 'Choose WhatsApp or email to send your requirements to our team.';
                document.getElementById('rm-contact-whatsapp').href = `https://wa.me/447355701322?text=${encodeURIComponent(message)}`;
                document.getElementById('rm-contact-email').href = `mailto:zara@claytonmiles.cc?subject=${encodeURIComponent(question ? 'Registered Manager CV package question' : '£495 Registered Manager CV shortlist')}&body=${encodeURIComponent(message)}`;
                background = [...document.body.children].filter(element => element !== contactModal && element.tagName !== 'SCRIPT').map(element => ({ element, inert: element.inert }));
                background.forEach(({ element }) => { element.inert = true; });
                contactModal.hidden = false;
                document.body.classList.add('modal-open');
                contactModal.getBoundingClientRect();
                contactModal.classList.add('is-open');
                contactModal.querySelector('button').focus({ preventScroll: true });
            });
        });
        contactModal.querySelectorAll('[data-rm-modal-close]').forEach(button => button.addEventListener('click', closeModal));
        document.addEventListener('keydown', event => {
            if (contactModal.hidden) return;
            if (event.key === 'Escape') { event.preventDefault(); closeModal(); }
            if (event.key === 'Tab') {
                const controls = [...contactModal.querySelectorAll('button, a[href]')];
                const first = controls[0], last = controls[controls.length - 1];
                if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
                else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
            }
        });
    }
    const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');
    if (!motionPreference.matches && 'IntersectionObserver' in window) {
        const revealTargets = document.querySelectorAll('.rm-pricing-heading, .rm-pricing-card, .rm-intro .section-heading, .rm-process-heading, .rm-process-timeline li, .rm-builder-copy, .rm-builder, .rm-section > .home-container > .section-heading, .rm-specialism-grid > article, .rm-coverage-copy, .rm-proof-grid > *, .rm-faq-grid > *, .rm-final .section-heading');
        const observer = new IntersectionObserver(entries => {
            entries.forEach(entry => {
                entry.target.classList.toggle('rm-in-view', entry.isIntersecting);
            });
        }, { threshold: 0, rootMargin: '0px 0px -24px 0px' });
        revealTargets.forEach(element => {
            element.classList.add('rm-scroll-reveal');
            observer.observe(element);
        });
        motionPreference.addEventListener('change', event => {
            if (event.matches) {
                observer.disconnect();
                revealTargets.forEach(element => element.classList.remove('rm-scroll-reveal', 'rm-in-view'));
            }
        });
    }
    const heading = document.querySelector('.rm-fitted-heading');
    if (heading) {
        const fitHeading = () => {
            const available = heading.clientWidth;
            heading.querySelectorAll('.hero-line').forEach(line => {
                line.style.fontSize = '32px';
                const width = line.querySelector('.rm-fit-text').getBoundingClientRect().width;
                if (width) line.style.fontSize = `${32 * available / width}px`;
            });
            requestAnimationFrame(() => {
                const hero = heading.closest('.home-hero');
                const breadcrumb = hero.querySelector('.rm-breadcrumb');
                if (!breadcrumb) return;
                const headerBottom = document.querySelector('.site-header')?.getBoundingClientRect().bottom || 60;
                const top = (headerBottom + heading.getBoundingClientRect().top - breadcrumb.offsetHeight) / 2;
                hero.style.setProperty('--hero-breadcrumb-top', `${Math.max(headerBottom + 12, top) - hero.getBoundingClientRect().top}px`);
            });
        };
        new ResizeObserver(fitHeading).observe(heading);
        const header = document.querySelector('.site-header');
        if (header) new ResizeObserver(fitHeading).observe(header);
        window.addEventListener('resize', fitHeading);
        document.fonts.ready.then(fitHeading);
        fitHeading();
    }
});
