/* Casa José · Montoro — JS sin dependencias */
(function () {
  'use strict';
  var d = document, $ = function (s, c) { return (c || d).querySelector(s); }, $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };

  /* Cabecera: fondo al hacer scroll + menú móvil */
  var head = $('.site-header'), tg = $('.nav-toggle');
  function onScroll() { head.classList.toggle('is-solid', window.scrollY > 40); }
  onScroll(); window.addEventListener('scroll', onScroll, { passive: true });
  if (tg) {
    tg.addEventListener('click', function () {
      var o = head.classList.toggle('is-open'); tg.setAttribute('aria-expanded', o);
      tg.textContent = o ? 'Cerrar' : 'Menú';
    });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && head.classList.contains('is-open')) { tg.click(); tg.focus(); } });
  }

  /* Imágenes que se descubren al entrar en pantalla */
  var ri = $$('.reveal-img');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: .15 });
    ri.forEach(function (i) { io.observe(i); });
  } else ri.forEach(function (i) { i.classList.add('in'); });

  /* Banda con parallax suave */
  var bg = $('.band__bg');
  if (bg && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    window.addEventListener('scroll', function () {
      var r = bg.parentNode.getBoundingClientRect();
      if (r.bottom > 0 && r.top < innerHeight) bg.style.transform = 'translateY(' + (r.top * -.12) + 'px)';
    }, { passive: true });
  }

  /* Carta: pestaña activa según scroll */
  var tabs = $$('.menu-nav a');
  if (tabs.length && 'IntersectionObserver' in window) {
    var secs = tabs.map(function (a) { return $(a.getAttribute('href')); });
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) tabs.forEach(function (a) { a.classList.toggle('is-active', a.getAttribute('href') === '#' + e.target.id); }); });
    }, { rootMargin: '-35% 0px -60% 0px' });
    secs.forEach(function (s) { if (s) so.observe(s); });
  }

  /* Galería: filtros + lightbox */
  var fs = $$('.filters button'), figs = $$('.gallery figure');
  fs.forEach(function (b) {
    b.addEventListener('click', function () {
      fs.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      figs.forEach(function (f) { f.hidden = b.dataset.f !== 'todo' && f.dataset.cat !== b.dataset.f; });
    });
  });
  var lb = $('dialog.lightbox');
  if (lb && lb.showModal) {
    var cur = 0, li = $('img', lb), lc = $('p', lb);
    function vis() { return figs.filter(function (f) { return !f.hidden; }); }
    function show(i) {
      var v = vis(); cur = (i + v.length) % v.length;
      var b = $('button', v[cur]); li.src = b.dataset.full; li.alt = $('img', b).alt; lc.textContent = $('figcaption', v[cur]).textContent;
    }
    figs.forEach(function (f) { $('button', f).addEventListener('click', function () { show(vis().indexOf(f)); lb.showModal(); }); });
    $('.lb-x', lb).addEventListener('click', function () { lb.close(); });
    $('.lb-p', lb).addEventListener('click', function () { show(cur - 1); });
    $('.lb-n', lb).addEventListener('click', function () { show(cur + 1); });
    lb.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') show(cur - 1); if (e.key === 'ArrowRight') show(cur + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });
  }

  /* Cookies y mapa (Google Maps solo se carga con consentimiento) */
  var KEY = 'cj-consent', ck = $('.cookie');
  function get() { try { return JSON.parse(localStorage.getItem(KEY)); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) {} }
  function maps() {
    $$('.map-box[data-src]').forEach(function (m) {
      if (m.querySelector('iframe')) return;
      var f = d.createElement('iframe'); f.src = m.dataset.src; f.title = 'Mapa con la ubicación de Casa José en Montoro';
      f.loading = 'lazy'; f.referrerPolicy = 'strict-origin-when-cross-origin'; f.allowFullscreen = true; m.appendChild(f);
      $$('.map-ph', m).forEach(function (p) { p.hidden = true; });
    });
  }
  function apply() { var c = get(); if (c && c.maps) maps(); }
  function open() { if (ck) { ck.hidden = false; $('h2', ck).focus(); } }
  if (ck) {
    if (!get()) ck.hidden = false;
    var cfg = $('.cookie__cfg', ck);
    $('[data-ck=all]', ck).addEventListener('click', function () { set({ maps: true, t: Date.now() }); ck.hidden = true; apply(); });
    $('[data-ck=none]', ck).addEventListener('click', function () { set({ maps: false, t: Date.now() }); ck.hidden = true; });
    $('[data-ck=cfg]', ck).addEventListener('click', function () { cfg.hidden = !cfg.hidden; $('[data-ck=save]', ck).hidden = cfg.hidden; });
    $('[data-ck=save]', ck).addEventListener('click', function () { set({ maps: $('#ck-maps').checked, t: Date.now() }); ck.hidden = true; apply(); });
  }
  $$('[data-cookies]').forEach(function (b) { b.addEventListener('click', open); });
  $$('[data-load-map]').forEach(function (b) { b.addEventListener('click', function () { set({ maps: true, t: Date.now() }); maps(); }); });
  apply();

  /* Formulario de contacto */
  var fm = $('form.form');
  if (fm) {
    var st = $('.form-status', fm);
    if (/[?&]enviado=1/.test(location.search) && st) { st.hidden = false; st.textContent = 'Mensaje enviado. Te responderemos lo antes posible.'; }
    fm.addEventListener('submit', function (e) {
      var bad = $$('[required]', fm).filter(function (i) { return i.type === 'checkbox' ? !i.checked : !i.value.trim(); });
      if (bad.length) { e.preventDefault(); st.hidden = false; st.className = 'form-status err'; st.textContent = 'Revisa los campos obligatorios y acepta la política de privacidad.'; bad[0].focus(); }
    });
  }
})();
