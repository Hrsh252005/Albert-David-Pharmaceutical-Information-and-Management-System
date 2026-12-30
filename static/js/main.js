document.addEventListener('DOMContentLoaded', () => {
    // Initialize Lucide SVG icons
    if (window.lucide && typeof window.lucide.createIcons === 'function') {
        window.lucide.createIcons();
    }

    // Responsive mobile navigation drawer
    const menuToggle = document.getElementById('mobileMenuToggle');
    const navDrawer = document.getElementById('mainNavDrawer');

    if (menuToggle && navDrawer) {
        const closeMenu = () => {
            navDrawer.classList.remove('is-open');
            menuToggle.setAttribute('aria-expanded', 'false');
        };

        menuToggle.addEventListener('click', () => {
            const isOpen = navDrawer.classList.toggle('is-open');
            menuToggle.setAttribute('aria-expanded', String(isOpen));
        });

        document.addEventListener('keydown', (event) => {
            if (event.key === 'Escape' && navDrawer.classList.contains('is-open')) {
                closeMenu();
                menuToggle.focus();
            }
        });

        document.addEventListener('click', (event) => {
            if (
                navDrawer.classList.contains('is-open') &&
                !navDrawer.contains(event.target) &&
                !menuToggle.contains(event.target)
            ) {
                closeMenu();
            }
        });
    }

    // Smooth scroll-reveal fade-up animations via IntersectionObserver
    const revealElements = document.querySelectorAll('.reveal-up');
    if (revealElements.length > 0) {
        const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

        if (prefersReducedMotion || !('IntersectionObserver' in window)) {
            revealElements.forEach((el) => el.classList.add('is-visible'));
        } else {
            const observer = new IntersectionObserver(
                (entries, obs) => {
                    entries.forEach((entry) => {
                        if (entry.isIntersecting) {
                            entry.target.classList.add('is-visible');
                            obs.unobserve(entry.target);
                        }
                    });
                },
                {
                    threshold: 0.12,
                    rootMargin: '0px 0px -30px 0px',
                }
            );

            revealElements.forEach((el) => observer.observe(el));
        }
    }
});
