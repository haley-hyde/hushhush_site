(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // typing reveal for the hero line, once
  var typed = document.getElementById('typed');
  if (typed && !reduce) {
    var text = typed.textContent, i = 0;
    typed.textContent = '';
    (function tick() {
      typed.textContent = text.slice(0, ++i);
      if (i < text.length) setTimeout(tick, 45);
    })();
  }

  // nav border on scroll
  var nav = document.querySelector('.nav');
  var onScroll = function () { nav.classList.toggle('scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // mobile menu
  var btn = document.querySelector('.menu-btn'), links = document.getElementById('nav-links');
  btn.addEventListener('click', function () {
    var open = links.classList.toggle('open');
    btn.setAttribute('aria-expanded', open);
    btn.textContent = open ? 'close()' : 'menu()';
  });
  links.addEventListener('click', function (e) {
    if (e.target.tagName === 'A') { links.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.textContent = 'menu()'; }
  });

  // photos turn to color when in the middle of the screen (covers phones, no hover)
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { e.target.classList.toggle('in-view', e.isIntersecting); });
    }, { rootMargin: '-35% 0px -35% 0px' });
    document.querySelectorAll('.photo').forEach(function (p) { io.observe(p); });
  }
})();
