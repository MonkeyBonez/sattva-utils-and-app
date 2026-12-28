/* Every lesson has n + 1 steps: its n verses, then the explanation.
 *   pos  0 … n-1 = resting on a verse,  n = the explanation,  n+1 = the verse after the lesson
 *   fill = (pos + arrived) / (n + 1), where `arrived` runs 0 → 1 as the lesson opens
 * One number still drives everything, so any part of a swipe is part of a step.
 */
(function () {
  'use strict';
  var LESSONS = window.SATTVIC_SWIPE_LESSONS;
  var MODES = [
    { id: 'rise', title: '1. Sheet rises with your swipe', note: 'The verse stays still. The sheet comes up exactly as far as you swipe, and sinks back if you let go early.' },
    { id: 'page', title: '2. Explanation is the next page', note: 'A normal page turn, with no sheet. The wheel stays above it.' },
    { id: 'unfold', title: '3. Unfolds under the verse', note: 'The verse shrinks up and the explanation opens below it, so you can read both.' }
  ];
  var pos = 0, arrived = 1, lesson = 4, L, n, anim = 0, aim = 0, fade = 0, intro = 0, drag = null, closed = false, screens = [];
  var spin = 0, spinning = 0, spun = false; // extra turn once the lesson is complete
  var still = window.matchMedia('(prefers-reduced-motion: reduce)');
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function smooth(t) { return t * t * (3 - 2 * t); }

  function render() {
    var q = clamp(pos - (n - 1), 0, 1), out = clamp(pos - n, 0, 1);
    screens.forEach(function (s) {
      var W = s.L.W, mode = s.mode.id;
      s.pgs.forEach(function (pg, k) { // k = n is the verse after the lesson
        var off = k - pos, last = k === n - 1;
        if (k === n) off = n + 1 - pos;
        else if (last && mode !== 'page' && pos > k) off = -out;
        pg.el.style.visibility = Math.abs(off) < 1 ? 'visible' : 'hidden';
        s.place(pg, off * W, 1 - smooth(clamp(Math.abs(off) / 0.4, 0, 1)));
        if (last && mode === 'unfold') {
          var u = smooth(q), k2 = 1 - (1 - s.small) * u;
          pg.el.style.transform = 'translate(' + off * W + 'px,' + (s.L.top - pg.el.offsetTop) * u + 'px) scale(' + k2 + ')';
          pg.by.style.opacity = out ? 0 : 1;
        }
      });
      if (mode === 'rise') {
        var up = closed ? 0 : q * (1 - out);
        s.sheet.style.visibility = up > 0.001 ? 'visible' : 'hidden';
        s.sheet.querySelector('.scrim').style.opacity = up;
        s.sheet.querySelector('section').style.transform = 'translateY(' + (1 - up) * 102 + '%)';
      } else {
        var x = mode === 'page' ? n - pos : -out, a = mode === 'page' ? 1 : clamp(q * 2 - 1, 0, 1);
        s.text.style.visibility = Math.abs(x) < 1 && q > 0 ? 'visible' : 'hidden';
        s.text.style.opacity = a;
        s.text.style.transform = 'translate(' + x * W + 'px,' + (mode === 'unfold' ? (1 - smooth(q)) * 60 : 0) + 'px)';
      }
      s.draw(clamp((pos + arrived) / (n + 1), 0, 1));
      if (spin) {
        var turn = 'rotate(' + (clamp((pos + arrived) / (n + 1), 0, 1) * 360 + spin * (1 - clamp(Math.abs(pos - n), 0, 1))) + ')';
        s.wheel.setAttribute('transform', turn); s.litWheel.setAttribute('transform', turn);
      }
      s.root.style.opacity = 1 - clamp(out * 2, 0, 1);
    });
    where.textContent = Math.round(clamp((pos + arrived) / (n + 1), 0, 1) * 100) + '% filled';
  }
  function light(on, slow) { screens.forEach(function (s) { s.svg.style.transition = 'opacity ' + (slow ? .8 : .15) + 's'; s.svg.style.opacity = on ? 1 : 0; }); }
  function show() { clearTimeout(fade); light(true); }
  function rest() { clearTimeout(fade); if (pos === n && !closed) return; fade = setTimeout(function () { light(false, true); }, 1400); }
  function stop() { cancelAnimationFrame(anim); anim = 0; }
  /* As in onboarding: one quick turn, then a slow one (a circle every 120 s) while the explanation is up. */
  function celebrate() {
    cancelAnimationFrame(spinning);
    if (still.matches || !wantSpin.checked) return;
    var t0 = null, from = spin, quick = spun ? 0 : 360; spun = true;
    spinning = requestAnimationFrame(function step(now) {
      if (t0 === null) t0 = now;
      var t = (now - t0) / 1000, u = clamp(t / 1.8, 0, 1);
      spin = from + quick * (1 - Math.pow(1 - u, 3)) + 3 * t; render();
      spinning = requestAnimationFrame(step);
    });
  }
  function calm() { cancelAnimationFrame(spinning); spin = ((spin + 180) % 360 + 360) % 360 - 180; } // unwind the short way
  function glide(to, v) {
    stop(); calm(); show(); aim = to = clamp(to, 0, n + 1);
    if (to < n) closed = false;
    function done() { pos = to; anim = 0; if (to === n + 1) closed = false; render(); rest(); if (to === n) celebrate(); }
    if (still.matches) return done();
    var w = 13, x0 = pos - to, t0 = null; v = clamp(v || 0, -6, 6);
    anim = requestAnimationFrame(function step(now) {
      if (t0 === null) t0 = now;
      var t = (now - t0) / 1000, x = (x0 + (v + w * x0) * t) * Math.exp(-w * t);
      if (Math.abs(x) < 0.002 && t > 0.1) return done();
      pos = clamp(to + x, 0, n + 1); render(); anim = requestAnimationFrame(step);
    });
  }
  function target() { return Math.round(pos); }
  function tap(d) { glide((anim ? aim : target()) + d, 0); }
  function close() { closed = true; calm(); render(); rest(); }

  function touch(s, scale) {
    var host = s.host;
    host.addEventListener('pointerdown', function (e) {
      if (e.target.closest('button')) return;
      var moving = anim !== 0; stop();
      drag = { x: e.clientX, y: e.clientY, from: pos, page: target(), moved: false, moving: moving, v: 0, lx: e.clientX, lt: e.timeStamp, w: 402 * scale(), sheet: !!e.target.closest('section'), scrim: !!e.target.closest('.scrim') };
      host.setPointerCapture(e.pointerId);
    });
    host.addEventListener('pointermove', function (e) {
      if (!drag) return;
      var dx = e.clientX - drag.x, dt = e.timeStamp - drag.lt;
      if (!drag.moved && Math.abs(dx) < 6) return;
      if (!drag.moved) { drag.moved = true; calm(); show(); }
      if (dt > 0) { drag.v = 0.6 * (-(e.clientX - drag.lx) / drag.w / dt * 1000) + 0.4 * drag.v; drag.lx = e.clientX; drag.lt = e.timeStamp; }
      pos = clamp(drag.from - dx / drag.w, Math.max(0, drag.page - 1), Math.min(n + 1, drag.page + 1)); render();
    });
    function up(e) {
      if (!drag) return;
      var d = drag, b = host.getBoundingClientRect(); drag = null;
      if (!d.moved) {
        if ((d.sheet || d.scrim) && (e.clientY - d.y > 40 || d.scrim)) return close();
        if (d.sheet) return;
        if (d.moving) glide(target(), 0); else if (e.type === 'pointerup') tap(e.clientX - b.left > b.width / 2 ? 1 : -1);
        return;
      }
      if (e.timeStamp - d.lt > 90) d.v = 0;
      var to = Math.abs(d.v) > 0.6 ? (d.v > 0 ? Math.floor(pos) + 1 : Math.ceil(pos) - 1) : target();
      glide(clamp(to, d.page - 1, d.page + 1), d.v);
    }
    host.addEventListener('pointerup', up); host.addEventListener('pointercancel', up);
  }
  function load() {
    stop(); cancelAnimationFrame(intro); closed = false; pos = 0; aim = 0; calm(); spin = 0; spun = false;
    L = LESSONS[lesson]; n = L.verses.length;
    screens.forEach(function (s) {
      s.fit(); s.pages.textContent = ''; s.build(L.verses.concat([L.verses[0]])); // one extra step
      s.root = s.svg.firstChild;
      s.pgs = L.verses.concat([L.next]).map(function (v) { return s.page(v); });
      s.host.appendChild(s.sheet); s.host.appendChild(s.text);
      [s.sheet, s.text].forEach(function (t) {
        t.querySelector('small').textContent = L.ref; t.querySelector('h3').textContent = L.line; t.querySelector('p').textContent = L.why;
      });
      var room = s.L.bottom - s.L.top, h = s.text.offsetHeight, last = s.pgs[n - 1].el;
      s.small = clamp((room - h - 26) / last.offsetHeight, 0.45, 0.66);
      s.text.style.top = (s.mode.id === 'unfold' ? s.L.top + last.offsetHeight * s.small + 22 : clamp(s.L.mid - h / 2, s.L.top, s.L.bottom - h)) + 'px';
    });
    show(); arrived = 0; render();
    if (still.matches) { arrived = 1; render(); return rest(); }
    var t0 = null;
    intro = requestAnimationFrame(function step(now) {
      if (t0 === null) t0 = now;
      var t = clamp((now - t0 - 350) / 700, 0, 1); arrived = smooth(t); render();
      if (t < 1) intro = requestAnimationFrame(step); else if (!drag && !anim) rest();
    });
  }
  function make(host, mode, framed) {
    var s = new window.SattvicScreen(host, 'g', { framed: framed, rim: 130, onFlip: function () {} });
    s.mode = mode;
    s.host.querySelectorAll('.bar.bottom button')[1].remove(); // the explanations button is gone from the app
    s.sheet = document.createElement('div'); s.sheet.className = 'explain';
    s.sheet.innerHTML = '<div class="scrim"></div><section role="dialog" aria-label="Explanation"><button aria-label="Close explanation"></button><small></small><h3></h3><p></p></section>';
    s.sheet.querySelector('button').onclick = close;
    s.svg.style.zIndex = 3;
    s.text = document.createElement('div'); s.text.className = 'text'; s.text.innerHTML = '<small></small><h3></h3><p></p>';
    s.host.setAttribute('aria-label', mode.title + '. Swipe or use the arrow keys.');
    s.fit = function () {}; screens.push(s); return s;
  }
  var wantSpin = document.createElement('input'); wantSpin.type = 'checkbox'; wantSpin.checked = true;
  var where = document.createElement('span'), only = new URLSearchParams(location.search).get('only');
  if (only) {
    document.body.textContent = ''; document.body.classList.add('solo');
    var main = document.createElement('main'); document.body.append(main);
    var one = make(main, MODES.find(function (m) { return m.id === only; }) || MODES[0], false);
    one.fit = function () { one.opts.framed = window.innerWidth > 600; document.body.classList.toggle('framed', one.opts.framed); };
    touch(one, function () { return main.clientWidth / 402; });
  } else {
    var c = document.getElementById('controls'); c.className = 'controls';
    c.innerHTML = '<label>Lesson <select></select></label><button type="button">Start again</button><button type="button">Switch to dark</button>'; var sl = document.createElement('label'); sl.append(wantSpin, 'Spin when complete'); sl.firstChild.style.width = 'auto'; c.append(sl, where);
    var sel = c.querySelector('select'), b = c.querySelectorAll('button');
    LESSONS.forEach(function (l, k) { sel.add(new Option(l.name, k)); }); sel.value = lesson;
    sel.onchange = function () { lesson = +sel.value; load(); };
    b[0].onclick = load;
    b[1].onclick = function () { var d = document.documentElement, k = d.dataset.theme !== 'dark'; d.dataset.theme = k ? 'dark' : 'light'; this.textContent = 'Switch to ' + (k ? 'light' : 'dark'); };
    MODES.forEach(function (m) {
      var card = document.createElement('article'); card.className = 'card';
      card.innerHTML = '<div class="slot"><div></div></div><h2></h2><p></p><a href="laststep.html?only=' + m.id + '">Open full screen</a>';
      card.querySelector('h2').textContent = m.title; card.querySelector('p').textContent = m.note;
      document.querySelector('.grid').append(card);
      var slot = card.firstChild, s = make(slot.firstChild, m, true), q = 1;
      s.host.style.cssText = 'width:402px;height:874px';
      s.fit = function () { q = Math.min(1, card.clientWidth / 402); slot.style.width = 402 * q + 'px'; slot.style.height = 874 * q + 'px'; s.host.style.transform = 'scale(' + q + ')'; };
      touch(s, function () { return q; });
    });
  }
  var idle = 0, base = null;
  document.addEventListener('wheel', function (e) { // trackpad, one step per swipe
    if (!e.target.closest('.screen') || Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return;
    e.preventDefault(); if (base === null) { stop(); calm(); base = target(); }
    show(); pos = clamp(pos + e.deltaX / 402, Math.max(0, base - 1), Math.min(n + 1, base + 1)); render();
    clearTimeout(idle); idle = setTimeout(function () { base = null; glide(target(), 0); }, 110);
  }, { passive: false });
  window.addEventListener('keydown', function (e) {
    if (/^(SELECT|INPUT)$/.test(e.target.tagName)) return;
    if (e.key === 'Escape' && pos === n) return close();
    var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (d) { e.preventDefault(); tap(d); }
  });
  var w = window.innerWidth; window.addEventListener('resize', function () { if (window.innerWidth !== w) { w = window.innerWidth; load(); } });
  window.sattvicLast = { get spin() { return spin; }, set: function (l, p, c) { cancelAnimationFrame(intro); lesson = l; load(); cancelAnimationFrame(intro); stop(); clearTimeout(fade); light(true); arrived = 1; pos = p; closed = !!c; render(); }, screens: screens, get pos() { return pos; }, lessons: LESSONS };
  document.fonts.load('30px "EB Garamond App"').then(load, load);
})();
