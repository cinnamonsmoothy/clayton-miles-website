document.addEventListener('DOMContentLoaded', () => {
    const animations = document.querySelectorAll('[data-lottie]');
    if (window.lottie && window.claytonMilesAnimationData) {
        const initialise = container => {
            const alternate = container.dataset.playback === 'alternate';
            let direction = 1;
            const animationData = window.claytonMilesAnimationData;
            const loopEnd = Number(container.dataset.loopEnd);
            if (loopEnd > animationData.ip && loopEnd < animationData.op) {
                animationData.op = loopEnd;
            }
            const animation = window.lottie.loadAnimation({
                container,
                renderer: 'svg',
                loop: !alternate,
                autoplay: true,
                // Script-loaded data also works when previewing directly over file://.
                animationData,
                rendererSettings: {
                    preserveAspectRatio: 'xMidYMid meet',
                    viewBoxSize: container.dataset.viewbox
                }
            });
            animation.addEventListener('DOMLoaded', () => {
                container.classList.add('is-ready');
            });
            if (alternate) {
                // Draw-on artwork reverses into the next pass rather than
                // snapping back to a blank first frame between repeats.
                animation.addEventListener('complete', () => {
                    direction *= -1;
                    animation.setDirection(direction);
                    animation.play();
                });
            }
        };
        if ('IntersectionObserver' in window) {
            const lazy = new IntersectionObserver(entries => {
                entries.forEach(entry => {
                    if (!entry.isIntersecting) return;
                    lazy.unobserve(entry.target);
                    initialise(entry.target);
                });
            }, { rootMargin: '200px' });
            animations.forEach(container => lazy.observe(container));
        } else animations.forEach(initialise);
    }

    const rotatingRole = document.querySelector('[data-rotating-roles]');
    if (rotatingRole) {
        // Overlay invisible titles to reserve the widest/tallest rotation state.
        // They share the heading's font and reflow automatically on resize.
        const slot = document.createElement('span');
        slot.className = 'hero-role-slot';
        rotatingRole.before(slot);
        slot.append(rotatingRole);
        rotatingRole.dataset.rotatingRoles.split('|').filter(Boolean).forEach(role => {
            const measure = document.createElement('span');
            measure.className = 'hero-role-measure';
            measure.setAttribute('aria-hidden', 'true');
            measure.textContent = role;
            slot.append(measure);
        });
    }
    const fittedHeading = document.querySelector('.fitted-sector-heading');
    if (fittedHeading) {
        const hero = fittedHeading.closest('.hgv-hero');
        const inner = hero.querySelector('.hgv-hero-inner');
        const lines = [...fittedHeading.children];
        const probe = document.createElement('span');
        probe.setAttribute('aria-hidden', 'true');
        probe.style.cssText = 'position:fixed;visibility:hidden;white-space:nowrap;pointer-events:none;';
        document.body.append(probe);
        const fitHeading = () => {
            const mobile = window.matchMedia('(max-width: 900px)').matches;
            const desktopFit = document.body.classList.contains('sector-landing-page');
            if (!mobile && !desktopFit) {
                lines.forEach(line => line.style.removeProperty('--fit-font'));
                return;
            }
            const headerHeight = document.querySelector('.site-header')?.getBoundingClientRect().height || 80;
            hero.style.setProperty('--hero-header-height', `${headerHeight}px`);
            const width = fittedHeading.clientWidth;
            const fonts = lines.map(line => {
                const style = getComputedStyle(line);
                const size = parseFloat(style.fontSize);
                probe.style.font = style.font;
                probe.style.fontSize = '100px';
                probe.style.letterSpacing = `${(parseFloat(style.letterSpacing) || 0) * 100 / size}px`;
                probe.style.wordSpacing = `${(parseFloat(style.wordSpacing) || 0) * 100 / size}px`;
                const texts = line.contains(rotatingRole)
                    ? rotatingRole.dataset.rotatingRoles.split('|') : [line.textContent];
                const longest = Math.max(...texts.map(text => {
                    probe.textContent = text;
                    return probe.getBoundingClientRect().width;
                }));
                return width / longest * 100 * 0.98;
            });
            const otherHeight = [...inner.children].filter(el => el !== fittedHeading && !el.matches('.hgv-breadcrumb')).reduce((total, el) => {
                const style = getComputedStyle(el);
                return total + el.getBoundingClientRect().height + parseFloat(style.marginTop) + parseFloat(style.marginBottom);
            }, 0);
            const heroStyle = getComputedStyle(hero);
            const headingGaps = (parseFloat(getComputedStyle(fittedHeading).rowGap) || 0) * (lines.length - 1);
            const available = hero.clientHeight - parseFloat(heroStyle.paddingTop) - parseFloat(heroStyle.paddingBottom) - otherHeight - headingGaps - 12;
            const scale = Math.min(1, Math.max(0, available) / (fonts.reduce((a, b) => a + b, 0) * 1.08));
            lines.forEach((line, i) => line.style.setProperty('--fit-font', `${fonts[i] * scale}px`));
            const breadcrumb = hero.querySelector('.hgv-breadcrumb');
            if (breadcrumb) {
                window.requestAnimationFrame(() => {
                    // Position within the hero, not the scrolled viewport. The
                    // fixed header stays on screen while the hero moves away;
                    // mixing those coordinates makes a resize move the crumb
                    // down into the heading when returning to the top.
                    const headingTop = fittedHeading.getBoundingClientRect().top - hero.getBoundingClientRect().top;
                    const breadcrumbTop = (headerHeight + headingTop - breadcrumb.getBoundingClientRect().height) / 2;
                    hero.style.setProperty('--hero-breadcrumb-top', `${breadcrumbTop}px`);
                });
            }
        };
        const observer = new ResizeObserver(fitHeading);
        observer.observe(hero);
        observer.observe(inner);
        const siteHeader = document.querySelector('.site-header');
        if (siteHeader) observer.observe(siteHeader);
        window.addEventListener('resize', fitHeading, { passive: true });
        document.fonts.ready.then(fitHeading);
        fitHeading();
    }
    if (rotatingRole && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
        const roles = rotatingRole.dataset.rotatingRoles.split('|').filter(Boolean);
        let roleIndex = 0;
        if (roles.length > 1) {
            window.setInterval(() => {
                rotatingRole.classList.add('is-changing');
                window.setTimeout(() => {
                    roleIndex = (roleIndex + 1) % roles.length;
                    rotatingRole.textContent = roles[roleIndex];
                    rotatingRole.classList.remove('is-changing');
                }, 240);
            }, 2200);
        }
    }

    if ('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
        document.documentElement.classList.add('reveal-ready');
        const observer = new IntersectionObserver(
            entries => entries.forEach(entry => entry.target.classList.toggle('is-visible', entry.isIntersecting)),
            { threshold: 0.1 }
        );
        document.querySelectorAll('.reveal').forEach(element => observer.observe(element));
    }
});
