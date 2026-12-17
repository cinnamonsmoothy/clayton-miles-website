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
