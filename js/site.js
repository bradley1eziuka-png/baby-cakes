/* Baby Cakes by Brit - site behaviour */

(function () {
  'use strict';

  /* Mobile navigation ---------------------------------------------------- */
  var toggle = document.querySelector('.menu-toggle');
  var mobileNav = document.getElementById('mobile-nav');

  if (toggle && mobileNav) {
    var setMenu = function (open) {
      toggle.setAttribute('aria-expanded', String(open));
      mobileNav.setAttribute('data-open', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      document.body.style.overflow = open ? 'hidden' : '';
    };

    toggle.addEventListener('click', function () {
      setMenu(toggle.getAttribute('aria-expanded') !== 'true');
    });

    mobileNav.addEventListener('click', function (e) {
      if (e.target.closest('a')) setMenu(false);
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        setMenu(false);
        toggle.focus();
      }
    });

    // A resize past the desktop breakpoint leaves the panel hidden by CSS,
    // so clear the scroll lock it would otherwise strand on <body>.
    window.addEventListener('resize', function () {
      if (window.innerWidth >= 900) setMenu(false);
    });
  }

  /* Scroll reveal -------------------------------------------------------- */
  var targets = document.querySelectorAll('[data-reveal]');

  if (!('IntersectionObserver' in window) ||
      window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    targets.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var el = entry.target;
        var delay = Number(el.getAttribute('data-reveal-delay') || 0);
        setTimeout(function () { el.classList.add('is-in'); }, delay);
        io.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });

    targets.forEach(function (el) { io.observe(el); });
  }

  /* Footer year ---------------------------------------------------------- */
  var year = document.querySelector('[data-year]');
  if (year) year.textContent = String(new Date().getFullYear());

  /* Quote form ----------------------------------------------------------- */
  var form = document.querySelector('[data-quote-form]');
  if (form) {
    // Stop past dates from reaching the inbox; events are always forward-looking.
    var dateField = form.querySelector('#event-date');
    if (dateField) dateField.min = new Date().toISOString().split('T')[0];

    var status = form.querySelector('[data-form-status]');
    var submit = form.querySelector('[type="submit"]');
    var checkGroup = form.querySelector('[data-service-group]');

    form.addEventListener('submit', function (e) {
      // Require at least one service so the quote has something to price.
      if (checkGroup) {
        var picked = checkGroup.querySelectorAll('input:checked').length > 0;
        if (!picked) {
          e.preventDefault();
          if (status) {
            status.textContent = 'Pick at least one service so we know what to quote.';
            status.dataset.state = 'error';
          }
          checkGroup.querySelector('input').focus();
          return;
        }
      }
      if (submit) {
        submit.disabled = true;
        submit.textContent = 'Sending…';
      }
    });

    // Clear the error the moment the visitor fixes it.
    if (checkGroup && status) {
      checkGroup.addEventListener('change', function () {
        if (status.dataset.state === 'error') {
          status.textContent = '';
          status.dataset.state = '';
        }
      });
    }
  }
})();
