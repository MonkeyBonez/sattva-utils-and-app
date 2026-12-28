/* The wheel reads the scroll position. Nothing else drives it.
 *   pos      = scroll position in pages from the lesson's first verse (0 at rest on verse 1, 0.4 mid-swipe)
 *   progress = clamp(pos / n, 0, 1): empty on verse 1, full once the last verse is swiped away
 * So a partial swipe is a partial step, letting go early drains it again, and a tap is the same scroll.
 * In the app: .onScrollGeometryChange { $0.contentOffset.x / $0.containerSize.width } gives pos,
 * and .onScrollPhaseChange says when to show the wheel and when to start the fade.
 */
(function () {
  'use strict';
  var LESSONS = [
 {
  "name": "14.22 to 14.25 (4 verses)",
  "verses": [
   [
    "14.22",
    "The Blessed Lord said, \"When light, activity, and delusion are present, he does not hate them, nor does he long for them when they are absent."
   ],
   [
    "14.23",
    "He who, seated like one unconcerned, is not moved by the dualities, and who, knowing that the dualities are active, is self-centered and does not move."
   ],
   [
    "14.24",
    "Who is the same in pleasure and pain, who dwells in the Self, to whom a clod of earth, a stone, and gold are all alike, who is the same to the dear and the unfriendly, who is firm, and to whom censure and praise are one and the same."
   ],
   [
    "14.25",
    "Who is the same in honor and dishonor, the same to friend and foe, abandoning all undertakings, he is said to have transcended the dualities."
   ]
  ],
  "ref": "14.22–25",
  "line": "Meet what comes without resisting, and what goes without longing.",
  "why": "Krishna describes someone who doesn't hate a state when it comes or long for it when it goes. They sit like a calm witness and let life move.",
  "prev": [
   "14.21",
   "Arjuna said, \"What are the marks of one who has transcended the three qualities, O Lord? What is their conduct, and how do they go beyond these three qualities?\""
  ],
  "next": [
   "14.26",
   "And he who serves Me with unwavering devotion, he, crossing beyond the dualities, is fit for becoming Brahman."
  ]
 },
 {
  "name": "4.16 to 4.18 (3 verses)",
  "verses": [
   [
    "4.16",
    "What is action? What is inaction? Even the wise are confused about this. Therefore, I shall teach you the nature of action and inaction, by knowing which you will be liberated from the evil of Samsara, the wheel of birth and death."
   ],
   [
    "4.17",
    "For verily, the true nature of action enjoined by the scriptures should be known, as well as that of forbidden or unlawful action, and of inaction; the nature of action is hard to understand."
   ],
   [
    "4.18",
    "He who sees inaction in action and action in inaction, he is wise among men; he is a yogi and performer of all actions."
   ]
  ],
  "ref": "4.16–18",
  "line": "Find stillness in the midst of action.",
  "why": "Krishna says that even the wise are puzzled by what action really is, and that a clear person can find stillness while acting. Calm doesn't have to wait until the work is over.",
  "prev": [
   "4.15",
   "Having known this, the ancient seekers of freedom also performed action; therefore, do thou also perform action, as the ancients did in days of yore."
  ],
  "next": [
   "4.19",
   "He whose undertakings are all devoid of desires and selfish purposes, and whose actions have been burned by the fire of knowledge, the wise call him a sage."
  ]
 },
 {
  "name": "6.10 to 6.15 (6 verses)",
  "verses": [
   [
    "6.10",
    "Let the yogi constantly strive to keep the mind steady, remaining in solitude, alone, with the body and mind controlled, and free from hope and greed."
   ],
   [
    "6.11",
    "In a clean spot, having established a firm seat of his own, neither too high nor too low, made of cloth, skin, and kusha grass layered one over the other."
   ],
   [
    "6.12",
    "There, having made the mind one-pointed, with the actions of the mind and senses controlled, let him, seated on the seat, practice Yoga for the purification of the self."
   ],
   [
    "6.13",
    "Let him firmly hold his body, head, and neck erect and still, gazing at the tip of his nose without looking around."
   ],
   [
    "6.14",
    "Serene-minded, fearless, firm in the vow of a Brahmachari, having controlled their mind, thinking of Me and balanced in mind, let them sit, having Me as their supreme goal."
   ],
   [
    "6.15",
    "Thus, always keeping the mind balanced, the yogi, with the mind controlled, attains the peace abiding in Me, culminating in liberation."
   ]
  ],
  "ref": "6.10–15",
  "line": "Make quiet time to gather and steady the mind.",
  "why": "Krishna gives practical advice: find a quiet, clean place, sit steadily, and gather the mind. Stillness is something you make room for, not something you wait to feel.",
  "prev": [
   "6.9",
   "He who is of the same mind towards the good-hearted, friends, enemies, the indifferent, the neutral, the hateful, the relatives, the righteous, and the unrighteous, excels."
  ],
  "next": [
   "6.16",
   "Verily, Yoga is not possible for him who eats too much, nor for him who does not eat at all, nor for him who sleeps too much, nor for him who is always awake, O Arjuna."
  ]
 },
 {
  "name": "2.14 to 2.15 (2 verses)",
  "verses": [
   [
    "2.14",
    "The contact of the senses with the objects, O son of Kunti, which causes heat and cold, pleasure and pain, has a beginning and an end; they are impermanent; endure them bravely, O Arjuna."
   ],
   [
    "2.15",
    "That firm man, whom surely these afflictions do not, O chief among men, to whom pleasure and pain are the same, is fit for attaining immortality."
   ]
  ],
  "ref": "2.14–15",
  "line": "Hold pleasure and pain lightly; both come and go.",
  "why": "Krishna compares pleasure and pain to heat and cold: they arrive, they stay a while, and they pass. Holding them lightly doesn't mean you stop feeling them. It means you remember that no feeling is permanent.",
  "prev": [
   "2.13",
   "Just as the embodied soul passes through childhood, youth, and old age in this body, so too does it pass into another body; the steadfast one does not grieve over this."
  ],
  "next": [
   "2.16",
   "The unreal has no being; there is no non-being of the real; the truth about both has been seen by the knowers of the truth (or the seers of the essence)."
  ]
 },
 {
  "name": "2.47 (1 verse)",
  "verses": [
   [
    "2.47",
    "Your right is only to work, but not to its results; do not let the results of action be your motive, nor let your attachment be to inaction."
   ]
  ],
  "ref": "2.47",
  "line": "Act without attachment to the outcome.",
  "why": "This is the heart of the Gita's teaching on work: the effort is yours, but the result is not. When you stop measuring yourself by how things turn out, you can put your whole attention into what you are doing.",
  "prev": [
   "2.46",
   "To the Brahmana who has known the Self, all the Vedas are of as much use as a reservoir of water would be in a place where there is a flood."
  ],
  "next": [
   "2.48",
   "Perform action, O Arjuna, being steadfast in Yoga, abandoning attachment and balanced in success and failure; evenness of mind is called Yoga."
  ]
 }
];
  var SIZES = [
    { rim: 96, title: 'Small', note: 'Sits between the two header icons.' },
    { rim: 130, title: 'Medium', note: 'Easier to see, a little closer to the words.' },
    { rim: 183, title: 'Large', note: 'The size in the last prototype. It pushes the verse down.' }
  ];
  var set = { lesson: 0, hold: 1200 }, screens = [], pos = 0, L, n, anim = 0, fade = 0, drag = null, open = false;
  var still = window.matchMedia('(prefers-reduced-motion: reduce)');
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function smooth(t) { return t * t * (3 - 2 * t); }

  function render() {
    screens.forEach(function (s) {
      s.pages2.forEach(function (pg, k) {
        var off = (k - 1) - pos, near = Math.abs(off) < 1;
        pg.el.style.visibility = near ? 'visible' : 'hidden';
        if (near) s.place(pg, off * s.L.W, 1 - smooth(clamp(Math.abs(off) / 0.4, 0, 1)));
      });
      s.draw(clamp(pos / n, 0, 1));
      s.gone.style.opacity = clamp(1 + pos * 2, 0, 1); // swiping back out of the lesson
    });
    where.textContent = pos < 0 ? 'Before the lesson' : Math.round(clamp(pos / n, 0, 1) * 100) + '% lit';
  }
  function show() { clearTimeout(fade); screens.forEach(function (s) { s.svg.style.transition = 'opacity .15s'; s.svg.style.opacity = 1; }); }
  function rest() { // settled: fade after a moment, unless the explanation is up
    clearTimeout(fade);
    if (open) return;
    fade = setTimeout(function () { screens.forEach(function (s) { s.svg.style.transition = 'opacity .8s'; s.svg.style.opacity = 0; }); }, set.hold);
  }
  function explain(on) {
    open = on;
    screens.forEach(function (s) { s.host.classList.toggle('explaining', on); });
    if (on) show(); else rest();
  }
  function glide(to, v) { // a critically damped spring that keeps the finger's speed
    cancelAnimationFrame(anim); show();
    to = clamp(to, -1, n);
    function done() { pos = to; render(); anim = 0; if (to === n) explain(true); else rest(); }
    if (still.matches) return done();
    var w = 14, x0 = pos - to, t0 = null; v = clamp(v || 0, -6, 6);
    anim = requestAnimationFrame(function step(now) {
      if (t0 === null) t0 = now;
      var t = (now - t0) / 1000, x = (x0 + (v + w * x0) * t) * Math.exp(-w * t);
      if (Math.abs(x) < 0.002 && t > 0.1) return done();
      pos = clamp(to + x, -1, n); render(); anim = requestAnimationFrame(step);
    });
  }
  function target() { return Math.round(pos); }
  function tap(d) { if (!open) glide((anim ? aim : target()) + d, 0); }
  var aim = 0, glide0 = glide;
  glide = function (to, v) { aim = clamp(to, -1, n); glide0(to, v); };

  function touch(host, scale) {
    host.addEventListener('pointerdown', function (e) {
      if (e.target.closest('button') || open) return;
      cancelAnimationFrame(anim); var moving = anim !== 0; anim = 0; // a finger can catch a page mid-turn
      drag = { x: e.clientX, y: e.clientY, from: pos, page: target(), moved: false, moving: moving, v: 0, lx: e.clientX, lt: e.timeStamp, w: 402 * scale() };
      host.setPointerCapture(e.pointerId);
    });
    host.addEventListener('pointermove', function (e) {
      if (!drag) return;
      var dx = e.clientX - drag.x, dt = e.timeStamp - drag.lt;
      if (!drag.moved && Math.abs(dx) < 6) return;
      if (!drag.moved) { drag.moved = true; show(); }
      if (dt > 0) { drag.v = 0.6 * (-(e.clientX - drag.lx) / drag.w / dt * 1000) + 0.4 * drag.v; drag.lx = e.clientX; drag.lt = e.timeStamp; }
      pos = clamp(drag.from - dx / drag.w, Math.max(-1, drag.page - 1), Math.min(n, drag.page + 1)); // one page at a time
      render();
    });
    function up(e) {
      if (!drag) return;
      var d = drag, b = host.getBoundingClientRect(); drag = null;
      if (e.timeStamp - d.lt > 90) d.v = 0;
      if (!d.moved) { if (d.moving) glide(target(), 0); else if (e.type === 'pointerup') tap(e.clientX - b.left > b.width / 2 ? 1 : -1); return; }
      var to = Math.abs(d.v) > 0.6 ? (d.v > 0 ? Math.floor(pos) + 1 : Math.ceil(pos) - 1) : target();
      glide(clamp(to, d.page - 1, d.page + 1), d.v);
    }
    host.addEventListener('pointerup', up); host.addEventListener('pointercancel', up);
  }
  function load() {
    cancelAnimationFrame(anim); anim = 0; open = false; pos = 0; aim = 0;
    L = LESSONS[set.lesson]; n = L.verses.length;
    screens.forEach(function (s) {
      s.fit(); s.host.classList.remove('explaining');
      s.pages.textContent = ''; s.build(L.verses);
      s.gone = s.svg.firstChild;
      s.pages2 = [L.prev].concat(L.verses, [L.next]).map(function (v) { return s.page(v); });
      s.host.appendChild(s.sheet);
      s.sheet.querySelector('small').textContent = L.ref; s.sheet.querySelector('h3').textContent = L.line; s.sheet.querySelector('p').textContent = L.why;
    });
    render(); show(); rest();
  }
  function make(host, size, framed) {
    var s = new window.SattvicScreen(host, 'g', { framed: framed, rim: size.rim, onFlip: function () {} });
    s.sheet = document.createElement('div'); s.sheet.className = 'explain';
    s.sheet.innerHTML = '<div class="scrim"></div><section role="dialog" aria-label="Explanation"><button aria-label="Close explanation"></button><small></small><h3></h3><p></p></section>';
    s.sheet.addEventListener('click', function (e) { if (!e.target.closest('section') || e.target.closest('button')) explain(false); });
    s.host.setAttribute('aria-label', 'Lesson, ' + size.title.toLowerCase() + ' wheel. Swipe or use the arrow keys.');
    s.fit = function () {}; screens.push(s); return s;
  }
  var where = document.createElement('span');
  function controls(host) {
    host.className = 'controls';
    host.innerHTML = '<label>Lesson <select></select></label><label>Swipe by hand <input type="range" min="0" max="1000" value="0" style="width:220px"></label>' +
      '<label>Fades after <input type="range" min="400" max="4000" step="400"><output></output></label><button type="button">Start again</button><button type="button">Switch to dark</button>';
    where.setAttribute('aria-live', 'off'); host.append(where);
    var sel = host.querySelector('select'), r = host.querySelectorAll('input'), o = host.querySelector('output'), b = host.querySelectorAll('button');
    LESSONS.forEach(function (l, k) { sel.add(new Option(l.name, k)); });
    sel.onchange = function () { set.lesson = +sel.value; r[0].value = 0; load(); };
    r[0].oninput = function () { cancelAnimationFrame(anim); anim = 0; if (open) explain(false); show(); pos = this.value / 1000 * n; render(); };
    r[0].onchange = function () { glide(target(), 0); };
    r[1].value = set.hold; o.textContent = '1.2 s'; r[1].oninput = function () { set.hold = +this.value; o.textContent = (set.hold / 1000).toFixed(1) + ' s'; };
    b[0].onclick = function () { r[0].value = 0; load(); };
    b[1].onclick = function () { var d = document.documentElement, k = d.dataset.theme !== 'dark'; d.dataset.theme = k ? 'dark' : 'light'; this.textContent = 'Switch to ' + (k ? 'light' : 'dark'); };
  }
  var solo = document.body.dataset.size;
  if (solo) {
    document.body.classList.add('solo');
    var host = document.createElement('main'); document.body.append(host);
    var one = make(host, SIZES[+solo], false);
    one.fit = function () { one.opts.framed = window.innerWidth > 600; document.body.classList.toggle('framed', one.opts.framed); };
    touch(host, function () { return host.clientWidth / 402; });
  } else {
    controls(document.getElementById('controls'));
    SIZES.forEach(function (z, k) {
      var card = document.createElement('article'); card.className = 'card';
      card.innerHTML = '<div class="slot"><div></div></div><h2></h2><p></p><a href="swipe-' + z.title.toLowerCase() + '.html">Open full screen</a>';
      card.querySelector('h2').textContent = z.title; card.querySelector('p').textContent = z.note;
      document.querySelector('.grid').append(card);
      var slot = card.firstChild, s = make(slot.firstChild, z, true), q = 1;
      s.host.style.cssText = 'width:402px;height:874px';
      s.fit = function () { q = Math.min(1, card.clientWidth / 402); slot.style.width = 402 * q + 'px'; slot.style.height = 874 * q + 'px'; s.host.style.transform = 'scale(' + q + ')'; };
      touch(s.host, function () { return q; });
    });
  }
  var idle = 0;
  document.addEventListener('wheel', function (e) { // trackpad
    if (!e.target.closest('.screen') || Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return;
    e.preventDefault(); if (open) return;
    cancelAnimationFrame(anim); anim = 0; show(); pos = clamp(pos + e.deltaX / 402, -1, n); render();
    clearTimeout(idle); idle = setTimeout(function () { glide(target(), 0); }, 110);
  }, { passive: false });
  window.addEventListener('keydown', function (e) {
    if (/^(SELECT|INPUT)$/.test(e.target.tagName)) return;
    if (open && (e.key === 'Escape' || e.key === 'ArrowLeft')) return explain(false);
    var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (d) { e.preventDefault(); tap(d); }
  });
  var w = window.innerWidth; window.addEventListener('resize', function () { if (window.innerWidth !== w) { w = window.innerWidth; load(); } });
  window.sattvicSwipe = { screens: screens, get pos() { return pos; }, get open() { return open; }, load: load, set: set, all: LESSONS };
  document.fonts.load('30px "EB Garamond App"').then(load, load);
})();
