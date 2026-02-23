// ============================================
// Electronic Library Management System
// Main JavaScript
// ============================================

document.addEventListener('DOMContentLoaded', function () {

    // ── Auto-dismiss alerts after 5 seconds ──
    const alerts = document.querySelectorAll('.alert-dismissible');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            alert.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
            alert.style.opacity = '0';
            alert.style.transform = 'translateY(-10px)';
            setTimeout(function () {
                alert.remove();
            }, 500);
        }, 5000);
    });

    // ── Smooth scroll for anchor links ──
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // ── Fade-in animation on scroll ──
    const fadeElements = document.querySelectorAll('.book-card, .stat-card, .category-card, .author-card');
    const observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });

    fadeElements.forEach(function (el) { observer.observe(el); });

    // ── Star rating interactive selection ──
    const ratingSelect = document.getElementById('id_rating');
    if (ratingSelect) {
        ratingSelect.addEventListener('change', function () {
            const preview = document.getElementById('rating-preview');
            if (preview) {
                const val = parseInt(this.value);
                let stars = '';
                for (let i = 1; i <= 5; i++) {
                    stars += i <= val
                        ? '<i class="bi bi-star-fill text-warning"></i>'
                        : '<i class="bi bi-star text-warning"></i>';
                }
                preview.innerHTML = stars;
            }
        });
    }

    // ── Navbar active link highlighting ──
    const currentPath = window.location.pathname;
    document.querySelectorAll('.navbar-nav .nav-link').forEach(function (link) {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    // ── Search form - prevent empty submissions ──
    const searchForms = document.querySelectorAll('.search-form');
    searchForms.forEach(function (form) {
        form.addEventListener('submit', function (e) {
            const input = form.querySelector('input[name="q"]');
            if (input && !input.value.trim()) {
                e.preventDefault();
                input.focus();
                input.classList.add('is-invalid');
                setTimeout(function () {
                    input.classList.remove('is-invalid');
                }, 2000);
            }
        });
    });

    // ── Tooltip initialization (Bootstrap) ──
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
});
