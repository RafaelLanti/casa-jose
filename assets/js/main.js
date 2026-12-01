/* Casa José · Montoro — JS sin dependencias */
(function () {
  'use strict';
  var d = document, $ = function (s, c) { return (c || d).querySelector(s); }, $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };

  /* Menú móvil */
  var head = $('.site-header'), tg = $('.nav-toggle');
  if (tg) {
    var tt = $('.nav-toggle__t', tg);
    tg.addEventListener('click', function () {
      var o = head.classList.toggle('is-open'); tg.setAttribute('aria-expanded', o);
      if (tt) tt.textContent = o ? 'Cerrar' : 'Menú';
    });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && head.classList.contains('is-open')) { tg.click(); tg.focus(); } });
    $$('.nav a').forEach(function (a) { a.addEventListener('click', function () { if (head.classList.contains('is-open')) tg.click(); }); });
  }

  /* Volver arriba */
  var up = $('.totop');
  if (up) {
    window.addEventListener('scroll', function () { up.hidden = window.scrollY < 700; }, { passive: true });
    up.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });
  }

  /* Imágenes que aparecen al entrar en pantalla (con respaldo por si falla el observador) */
  var ri = $$('.reveal-img');
  function showAll() { ri.forEach(function (i) { i.classList.add('in'); }); }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: .1 });
    ri.forEach(function (i) { io.observe(i); });
    setTimeout(showAll, 4000);
  } else showAll();

  /* Banda con parallax suave */
  var bg = $('.band__bg');
  if (bg && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    window.addEventListener('scroll', function () {
      var r = bg.parentNode.getBoundingClientRect();
      if (r.bottom > 0 && r.top < innerHeight) bg.style.transform = 'translateY(' + (r.top * -.12) + 'px)';
    }, { passive: true });
  }

  /* Estado del local: abierto / cerrado según el horario (hora de Madrid) */
  var SCH = { 0: [[780, 960], [1200, 1440]], 1: [], 2: [[1200, 1440]], 3: [[1200, 1440]], 4: [[750, 960], [1200, 1440]], 5: [[780, 960], [1200, 1500]], 6: [[780, 960], [1200, 1560]] };
  var DN = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
  function madrid() {
    var o = {};
    new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Madrid', weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false }).formatToParts(new Date()).forEach(function (x) { o[x.type] = x.value; });
    return { d: { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 }[o.weekday], m: (parseInt(o.hour, 10) % 24) * 60 + parseInt(o.minute, 10) };
  }
  function hm(m) { if (m === 1440) return '24:00'; m = m % 1440; var mi = m % 60; return Math.floor(m / 60) + ':' + (mi < 10 ? '0' : '') + mi; }
  function status() {
    var n = madrid(), i, p = SCH[(n.d + 6) % 7], c = SCH[n.d];
    for (i = 0; i < p.length; i++) if (p[i][1] > 1440 && n.m < p[i][1] - 1440) return { open: true, text: 'Abierto ahora · hasta las ' + hm(p[i][1] - 1440) };
    for (i = 0; i < c.length; i++) if (n.m >= c[i][0] && n.m < c[i][1]) return { open: true, text: 'Abierto ahora · hasta las ' + hm(c[i][1]) };
    for (var k = 0; k < 8; k++) {
      var dd = (n.d + k) % 7, s = SCH[dd];
      for (i = 0; i < s.length; i++) if (k > 0 || s[i][0] > n.m) {
        var cuando = k === 0 ? 'hoy' : k === 1 ? 'mañana' : 'el ' + DN[dd];
        return { open: false, text: 'Cerrado ahora · abrimos ' + cuando + ' a las ' + hm(s[i][0]) };
      }
    }
    return { open: false, text: 'Consulta el horario' };
  }
  var st = status();
  if (window.innerWidth <= 800) st.text = st.text.replace('Abierto ahora · hasta las', 'Abierto · hasta las').replace('Cerrado ahora · abrimos', 'Cerrado · abre').replace(' a las ', ' ');
  $$('.js-status').forEach(function (e) { e.textContent = st.text; });
  $$('.status').forEach(function (e) { e.classList.add(st.open ? 'is-open' : 'is-closed'); });
  var hoy = String(madrid().d);
  $$('.hours tr').forEach(function (r) { if (r.dataset.d === hoy) r.classList.add('is-today'); });

  /* Carta: pestaña activa según scroll */
  var tabs = $$('.menu-nav a').filter(function (a) { return a.getAttribute('href').charAt(0) === '#'; });
  if (tabs.length && 'IntersectionObserver' in window) {
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) tabs.forEach(function (a) { a.classList.toggle('is-active', a.getAttribute('href') === '#' + e.target.id); }); });
    }, { rootMargin: '-35% 0px -60% 0px' });
    tabs.forEach(function (a) { var s = $(a.getAttribute('href')); if (s) so.observe(s); });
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
    var vis = function () { return figs.filter(function (f) { return !f.hidden; }); };
    var show = function (i) {
      var v = vis(); cur = (i + v.length) % v.length;
      var b = $('button', v[cur]); li.src = b.dataset.full; li.alt = $('img', b).alt; var fc = $('figcaption', v[cur]); lc.textContent = fc ? fc.textContent : '';
    };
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

  /* Formulario de contacto: valida y abre el correo con el mensaje ya redactado */
  var fm = $('form.form');
  if (fm) {
    var fs2 = $('.form-status', fm);
    var say = function (msg, err) { fs2.hidden = false; fs2.className = 'form-status' + (err ? ' err' : ''); fs2.textContent = msg; };
    fm.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = function (n) { var i = fm.elements[n]; return i ? i.value.trim() : ''; };
      if (v('web')) return;
      var bad = $$('[required]', fm).filter(function (i) { return i.type === 'checkbox' ? !i.checked : !i.value.trim(); });
      if (bad.length) { say('Revisa los campos obligatorios y acepta la política de privacidad.', true); bad[0].focus(); return; }
      var to = (fm.getAttribute('action') || '').replace('mailto:', '');
      var body = 'Nombre: ' + v('nombre') + '\nCorreo: ' + v('email') + '\nTeléfono: ' + v('telefono') + '\n\n' + v('mensaje');
      say('Se abrirá tu aplicación de correo con el mensaje preparado. Pulsa «enviar» allí para terminar.');
      window.location.href = 'mailto:' + to + '?subject=' + encodeURIComponent('Mensaje desde la web de Casa José') + '&body=' + encodeURIComponent(body);
    });
  }
})();
