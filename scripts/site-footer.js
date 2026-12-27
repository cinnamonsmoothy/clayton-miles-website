class ClaytonMilesFooter extends HTMLElement {
    connectedCallback() {
        const compact = this.hasAttribute('compact');
        const contactBar = `
            <nav class="mobile-contact-bar is-scroll-hidden" aria-label="Contact Clayton Miles" aria-hidden="true" inert>
                <a class="mobile-contact-bar-whatsapp" href="https://wa.me/447355701322?text=Hi%20Clayton%20Miles%2C%20I%27d%20like%20to%20speak%20with%20your%20team." target="_blank" rel="noopener noreferrer">
                    <svg class="mobile-whatsapp-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M20.52 3.48A11.9 11.9 0 0 0 12.05 0C5.46 0 .1 5.36.1 11.95c0 2.1.55 4.15 1.6 5.95L0 24l6.26-1.64a11.96 11.96 0 0 0 5.79 1.48h.01C18.64 23.84 24 18.48 24 11.89c0-3.19-1.24-6.19-3.48-8.41ZM12.06 21.82h-.01a9.92 9.92 0 0 1-5.05-1.38l-.36-.21-3.72.97.99-3.62-.24-.37a9.9 9.9 0 0 1-1.52-5.26c0-5.48 4.46-9.94 9.95-9.94a9.85 9.85 0 0 1 7.03 2.91 9.88 9.88 0 0 1 2.91 7.03c0 5.48-4.46 9.94-9.98 9.87Zm5.45-7.44c-.3-.15-1.77-.87-2.04-.97-.28-.1-.48-.15-.68.15s-.77.97-.95 1.17c-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.48-1.77-1.65-2.07-.18-.3-.02-.46.13-.61.13-.14.3-.35.45-.52.15-.18.2-.3.3-.5.1-.2.05-.38-.02-.53-.08-.15-.68-1.62-.93-2.22-.24-.58-.49-.5-.68-.51h-.57c-.2 0-.53.07-.8.37-.28.3-1.05 1.02-1.05 2.49s1.07 2.89 1.22 3.09c.15.2 2.1 3.2 5.09 4.49.71.31 1.27.49 1.7.62.71.22 1.36.19 1.87.12.57-.09 1.77-.73 2.02-1.43.25-.7.25-1.3.18-1.42-.08-.13-.28-.2-.58-.35Z"/></svg>
                    <span class="mobile-contact-label">WhatsApp us<span class="mobile-contact-online"><span aria-hidden="true"></span>Online</span></span>
                </a>
                <a class="mobile-contact-bar-email" href="mailto:zara@claytonmiles.cc?subject=Recruitment%20enquiry">
                    <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>
                    <span>Email us</span>
                </a>
            </nav>
            <nav class="desktop-whatsapp is-scroll-hidden" aria-label="Contact our recruitment team" aria-hidden="true" inert>
            <a class="desktop-contact-whatsapp" href="https://wa.me/447355701322?text=Hi%20Clayton%20Miles%2C%20I%27d%20like%20to%20speak%20with%20your%20team." target="_blank" rel="noopener noreferrer">
                <svg class="desktop-whatsapp-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M20.52 3.48A11.9 11.9 0 0 0 12.05 0C5.46 0 .1 5.36.1 11.95c0 2.1.55 4.15 1.6 5.95L0 24l6.26-1.64a11.96 11.96 0 0 0 5.79 1.48h.01C18.64 23.84 24 18.48 24 11.89c0-3.19-1.24-6.19-3.48-8.41ZM12.06 21.82h-.01a9.92 9.92 0 0 1-5.05-1.38l-.36-.21-3.72.97.99-3.62-.24-.37a9.9 9.9 0 0 1-1.52-5.26c0-5.48 4.46-9.94 9.95-9.94a9.85 9.85 0 0 1 7.03 2.91 9.88 9.88 0 0 1 2.91 7.03c0 5.48-4.46 9.94-9.98 9.87Zm5.45-7.44c-.3-.15-1.77-.87-2.04-.97-.28-.1-.48-.15-.68.15s-.77.97-.95 1.17c-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.48-1.77-1.65-2.07-.18-.3-.02-.46.13-.61.13-.14.3-.35.45-.52.15-.18.2-.3.3-.5.1-.2.05-.38-.02-.53-.08-.15-.68-1.62-.93-2.22-.24-.58-.49-.5-.68-.51h-.57c-.2 0-.53.07-.8.37-.28.3-1.05 1.02-1.05 2.49s1.07 2.89 1.22 3.09c.15.2 2.1 3.2 5.09 4.49.71.31 1.27.49 1.7.62.71.22 1.36.19 1.87.12.57-.09 1.77-.73 2.02-1.43.25-.7.25-1.3.18-1.42-.08-.13-.28-.2-.58-.35Z"/></svg>
                <span>WhatsApp us<small>Speak to our recruitment team</small></span>
            </a>
            <a class="desktop-contact-email" href="mailto:zara@claytonmiles.cc?subject=Recruitment%20enquiry">
                <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>
                <span>Email us</span>
            </a>
            </nav>`;

        if (compact) {
            this.innerHTML = `
                <footer class="site-footer shared-site-footer shared-site-footer-compact">
                    <div class="home-container compact-footer-row">
                        <span>© 2026 Clayton Miles Recruitment</span>
                        <span>27 Old Gloucester Street, London, WC1N 3AX</span>
                        <nav aria-label="Footer navigation"><a href="/">Home</a><a href="/contact.html">Contact</a></nav>
                    </div>
                </footer>` + contactBar;
            this.setupContactBar();
            return;
        }

        this.innerHTML = `
            <footer class="site-footer shared-site-footer">
                <div class="home-container footer-grid shared-footer-grid">
                    <div class="footer-brand">
                        <a href="/" aria-label="Clayton Miles Recruitment home"><img src="/images/logo.png" alt="Clayton Miles Recruitment" width="292" height="87"></a>
                        <p>Specialist recruitment, thoughtfully matched.</p>
                    </div>
                    <nav class="footer-column" aria-label="Hire staff">
                        <h2>Hire staff</h2>
                        <a href="/#sectors">All sectors</a>
                        <a href="/registered-manager-recruitment">Registered Manager recruitment · £495</a>
                        <a href="/staffing-solutions.html?type=permanent">Permanent staffing</a>
                        <a href="/staffing-solutions.html?type=temporary">Temporary staffing</a>
                    </nav>
                    <nav class="footer-column" aria-label="Sectors">
                        <h2>Sectors</h2>
                        <a href="/healthcare-recruitment">Healthcare</a>
                        <a href="/childrens-residential-care-recruitment">Children’s residential care</a>
                        <a href="/social-care-recruitment">Adult social care</a>
                        <a href="/hospitality-recruitment">Hospitality</a>
                        <a href="/engineering-recruitment">Engineering</a>
                        <a href="/logistics-transport-recruitment">Logistics & transport</a>
                        <a href="/admin-recruitment">Admin recruitment</a>
                        <a href="/hr-recruitment">HR recruitment</a>
                        <a href="/payroll-recruitment">Payroll recruitment</a>
                        <a href="/document-controller-recruitment">Document controller recruitment</a>
                        <a href="/automotive-recruitment">Automotive</a>
                        <a href="/art-gallery-recruitment">Art & galleries</a>
                    </nav>
                    <nav class="footer-column" aria-label="Locations">
                        <h2>Locations</h2>
                        <a href="/locations/london">London</a>
                        <a href="/locations/manchester">Manchester</a>
                        <a href="/locations/birmingham">Birmingham</a>
                        <a href="/locations/leeds">Leeds</a>
                        <a href="/locations/edinburgh">Edinburgh</a>
                    </nav>
                    <nav class="footer-column" aria-label="Find work">
                        <h2>Find work</h2>
                        <a href="/vacancies.html">Current vacancies</a>
                        <a href="mailto:zara@claytonmiles.cc?subject=CV%20Submission">Send your CV</a>
                    </nav>
                    <div class="footer-column">
                        <h2>Contact</h2>
                        <a href="/contact.html">Contact page</a>
                        <a href="https://wa.me/447355701322?text=Hi%20Clayton%20Miles%2C%20I%27d%20like%20to%20speak%20with%20your%20team." target="_blank" rel="noopener noreferrer">WhatsApp us</a>
                        <a href="tel:+447355701322">07355 701322</a>
                        <a href="mailto:zara@claytonmiles.cc">zara@claytonmiles.cc</a>
                    </div>
                </div>
                <div class="home-container footer-bottom">
                    <span>© 2026 Clayton Miles Recruitment</span>
                    <span>27 Old Gloucester Street, London, WC1N 3AX</span>
                </div>
            </footer>` + contactBar;
        this.setupContactBar();
    }

    setupContactBar() {
        this.scrollController?.abort();
        this.scrollController = new AbortController();
        const bar = this.querySelector('.mobile-contact-bar');
        const desktopWhatsApp = this.querySelector('.desktop-whatsapp');
        let desktopLastScrollY = Math.max(0, window.scrollY);
        const updateDesktopWhatsApp = () => {
            const maxScrollY = Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
            const currentScrollY = Math.min(maxScrollY, Math.max(0, window.scrollY));
            const movement = currentScrollY - desktopLastScrollY;
            if (currentScrollY > 80 && Math.abs(movement) <= 4) return;
            const visible = currentScrollY > 80 && movement > 0;
            desktopWhatsApp.classList.toggle('is-scroll-hidden', !visible);
            desktopWhatsApp.setAttribute('aria-hidden', String(!visible));
            desktopWhatsApp.inert = !visible;
            desktopLastScrollY = currentScrollY;
        };
        updateDesktopWhatsApp();
        let lastScrollY = Math.max(0, window.scrollY);
        const setVisible = visible => {
            bar.classList.toggle('is-scroll-hidden', !visible);
            bar.setAttribute('aria-hidden', String(!visible));
            bar.inert = !visible;
        };
        window.addEventListener('scroll', () => {
            updateDesktopWhatsApp();
            // Clamp overscroll so a bounce at either edge cannot reverse direction.
            const maxScrollY = Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
            const currentScrollY = Math.min(maxScrollY, Math.max(0, window.scrollY));
            const movement = currentScrollY - lastScrollY;
            const hero = document.querySelector('main > section:first-child');
            const heroBottom = hero
                ? hero.getBoundingClientRect().bottom + currentScrollY
                : window.innerHeight;
            const revealAfter = document.body.classList.contains('rm-page') && window.innerWidth <= 900 ? 80 : heroBottom;
            if (currentScrollY <= revealAfter) {
                setVisible(false);
                lastScrollY = currentScrollY;
            } else if (Math.abs(movement) > 4) {
                setVisible(movement > 0);
                lastScrollY = currentScrollY;
            }
        }, { passive: true, signal: this.scrollController.signal });
    }

    disconnectedCallback() {
        this.scrollController?.abort();
    }
}

customElements.define('site-footer', ClaytonMilesFooter);
