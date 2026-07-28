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

  /* Mobile carousels ------------------------------------------------------
     [data-carousel] tracks become horizontal scroll-snap rows under 900px
     (see site.css); this only wires the prev/next buttons and, where
     data-carousel-auto="<ms>" is set, an autoplay timer that advances one
     card at a time and loops back to the start at the end. Autoplay never
     runs at 900px+ or under prefers-reduced-motion, since the desktop grid
     it would be scrolling isn't a carousel at all. */
  var carouselMedia = window.matchMedia('(max-width: 899px)');
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  document.querySelectorAll('[data-carousel]').forEach(function (track) {
    var wrap = track.closest('[data-carousel-wrap]') || track.parentElement;
    var prevBtn = wrap.querySelector('[data-carousel-prev]');
    var nextBtn = wrap.querySelector('[data-carousel-next]');
    var autoMs = Number(track.getAttribute('data-carousel-auto') || 0);
    var timer = null;

    function stepWidth() {
      var first = track.children[0];
      if (!first) return track.clientWidth;
      var gap = parseFloat(getComputedStyle(track).columnGap || getComputedStyle(track).gap || '0');
      return first.getBoundingClientRect().width + gap;
    }

    function scrollByStep(dir) {
      track.scrollBy({ left: dir * stepWidth(), behavior: 'smooth' });
    }

    function advance() {
      var atEnd = track.scrollLeft + track.clientWidth >= track.scrollWidth - 4;
      if (atEnd) track.scrollTo({ left: 0, behavior: 'smooth' });
      else scrollByStep(1);
    }

    function stop() {
      if (timer) { clearInterval(timer); timer = null; }
    }

    function start() {
      stop();
      if (!autoMs || reduceMotion || !carouselMedia.matches) return;
      timer = setInterval(advance, autoMs);
    }

    if (prevBtn) prevBtn.addEventListener('click', function () { stop(); scrollByStep(-1); start(); });
    if (nextBtn) nextBtn.addEventListener('click', function () { stop(); advance(); start(); });

    // Don't fight a mid-swipe: pause while the visitor is actively touching
    // or dragging the track, resume once they let go.
    track.addEventListener('pointerdown', stop);
    track.addEventListener('pointerup', start);
    track.addEventListener('mouseenter', stop);
    track.addEventListener('mouseleave', start);

    start();
    if (carouselMedia.addEventListener) carouselMedia.addEventListener('change', start);
  });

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
