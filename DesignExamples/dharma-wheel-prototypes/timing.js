/* When should the wheel spin? Two readers, one wheel (top, fading), different meaning.
 *   after  : page turns, then the wheel spins. Lit = where you are, i / n. Full on arriving at the last verse.
 *   before : wheel spins, then the page turns. Lit = what you have finished, (i - 1) / n. Leaving the last
 *            verse completes the circle, and the explanation opens from it.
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
  "why": "Krishna describes someone who doesn't hate a state when it comes or long for it when it goes. They sit like a calm witness and let life move."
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
  "why": "Krishna says that even the wise are puzzled by what action really is, and that a clear person can find stillness while acting. Calm doesn't have to wait until the work is over."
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
  "why": "Krishna gives practical advice: find a quiet, clean place, sit steadily, and gather the mind. Stillness is something you make room for, not something you wait to feel."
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
  "why": "Krishna compares pleasure and pain to heat and cold: they arrive, they stay a while, and they pass. Holding them lightly doesn't mean you stop feeling them. It means you remember that no feeling is permanent."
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
  "why": "This is the heart of the Gita's teaching on work: the effort is yours, but the result is not. When you stop measuring yourself by how things turn out, you can put your whole attention into what you are doing."
 }
];
  var MODES = {
    before: { title: 'Spin, then turn the page', feel: 'The wheel shows what you have finished. Verse 1 starts empty, and each step lights as you leave a verse.',
      end: 'Leaving the last verse completes the circle, which stays lit above the explanation.', cost: 'Every page turn waits for the spin.' },
    after: { title: 'Turn the page, then spin', feel: 'The wheel shows where you are. Verse 1 lights the first step as the lesson opens, and each step lights as you arrive.',
      end: 'The circle is already full on the last verse, so the explanation opens with nothing left to complete.', cost: 'The circle finishes before you have read the last verse.' }
  };
  var FLIP = 420, set = { lesson: 0, spin: 700, hold: 1500 }, readers = [];
  var still = window.matchMedia('(prefers-reduced-motion: reduce)');
  function ease(t) { return t * t * (3 - 2 * t); }
  function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  function tween(ms, fn) {
    if (still.matches || ms <= 0) { fn(1); return Promise.resolve(); }
    return new Promise(function (done) {
      var t0 = null;
      requestAnimationFrame(function step(now) {
        if (t0 === null) t0 = now;
        var t = Math.min(1, (now - t0) / ms); fn(ease(t));
        if (t < 1) requestAnimationFrame(step); else done();
      });
    });
  }

  function Reader(host, mode, framed) {
    var me = this;
    this.mode = mode; this.i = 0; this.busy = false; this.next = 0; this.run = 0;
    this.s = new window.SattvicScreen(host, 'g', { framed: framed, onFlip: function (d) { me.go(d); } });
    this.sheet = document.createElement('div');
    this.sheet.className = 'explain';
    this.sheet.innerHTML = '<div class="scrim"></div><section role="dialog" aria-label="Explanation"><button aria-label="Close explanation"></button><small></small><h3></h3><p></p></section>';
    ['pointerdown', 'pointerup'].forEach(function (e) { me.sheet.addEventListener(e, function (x) { x.stopPropagation(); }); });
    this.sheet.addEventListener('click', function (e) { if (!e.target.closest('section') || e.target.closest('button')) me.close(); });
  }
  Reader.prototype.lit = function (i) { var n = this.L.verses.length; return (this.mode === 'after' ? i + 1 : i) / n; };
  Reader.prototype.spin = function (to) {
    var s = this.s, from = s.p, run = this.run, me = this;
    s.wake(set.spin, set.hold);
    return tween(set.spin, function (e) { if (run === me.run) s.draw(from + (to - from) * e); });
  };
  Reader.prototype.turn = function (d) {
    var s = this.s, me = this, run = this.run, old = s.cur, pg = s.page(this.L.verses[this.i + d]);
    this.i += d; s.cur = pg; s.place(pg, d * s.L.W, 0); s.label(this.L.verses, this.i);
    return tween(FLIP, function (e) {
      if (run !== me.run) return;
      s.place(old, -d * s.L.W * e, Math.max(0, 1 - e * 2)); s.place(pg, d * s.L.W * (1 - e), Math.max(0, e * 2 - 1));
      if (e === 1) { s.place(pg, 0, 1); s.drop(old); }
    });
  };
  Reader.prototype.open = async function () {
    var run = ++this.run;
    this.L = LESSONS[set.lesson]; this.i = 0; this.busy = false; this.next = 0;
    this.s.host.classList.remove('explaining');
    this.s.show(this.L.verses, 0); this.s.host.appendChild(this.sheet);
    this.sheet.querySelector('small').textContent = this.L.ref;
    this.sheet.querySelector('h3').textContent = this.L.line;
    this.sheet.querySelector('p').textContent = this.L.why;
    this.s.draw(0); this.s.wake(set.spin, set.hold);
    if (this.mode === 'after') { this.busy = true; await wait(450); if (run !== this.run) return; await this.spin(this.lit(0)); if (run === this.run) this.settle(); }
  };
  Reader.prototype.settle = function () { this.busy = false; var d = this.next; this.next = 0; if (d) this.go(d); };
  Reader.prototype.go = async function (d) {
    if (this.s.host.classList.contains('explaining')) { if (d < 0) this.close(); return; }
    if (this.busy) { this.next = d; return; }   // one tap is remembered, as in the app
    var last = this.L.verses.length - 1, run = this.run;
    if (d < 0 && this.i === 0) return;
    this.busy = true;
    if (d > 0 && this.i === last) {
      if (this.mode === 'before' && this.s.p < 1) { await this.spin(1); await wait(200); }
      if (run !== this.run) return;
      if (this.mode === 'before') this.s.wake(0, 1e8);
      this.s.host.classList.add('explaining');
    } else if (d > 0 && this.mode === 'before') { await this.spin(this.lit(this.i + 1)); if (run === this.run) await this.turn(1); }
    else if (d > 0) { await this.turn(1); if (run === this.run) await this.spin(this.lit(this.i)); }
    else await Promise.all([this.turn(-1), this.spin(this.lit(this.i))]);
    if (run === this.run) this.settle();
  };
  Reader.prototype.close = function () { this.s.host.classList.remove('explaining'); this.s.wake(0, set.hold); };

  function openAll() { readers.forEach(function (r) { r.fit && r.fit(); r.open(); }); }
  function controls(host) {
    host.className = 'controls';
    host.innerHTML = '<label>Lesson <select></select></label><label>Spin <input type="range" min="200" max="1500" step="100"><output></output></label>' +
      '<label>Fades after <input type="range" min="500" max="4000" step="500"><output></output></label><button type="button">Start again</button><button type="button">Switch to dark</button>';
    var sel = host.querySelector('select'), r = host.querySelectorAll('input'), o = host.querySelectorAll('output'), b = host.querySelectorAll('button');
    LESSONS.forEach(function (l, k) { sel.add(new Option(l.name, k)); });
    sel.onchange = function () { set.lesson = +sel.value; openAll(); };
    function put() { o[0].textContent = (set.spin / 1000).toFixed(1) + ' s'; o[1].textContent = (set.hold / 1000).toFixed(1) + ' s'; }
    r[0].value = set.spin; r[1].value = set.hold; put();
    r[0].oninput = function () { set.spin = +this.value; put(); }; r[1].oninput = function () { set.hold = +this.value; put(); };
    b[0].onclick = openAll;
    b[1].onclick = function () { var d = document.documentElement, k = d.dataset.theme !== 'dark'; d.dataset.theme = k ? 'dark' : 'light'; this.textContent = 'Switch to ' + (k ? 'light' : 'dark'); };
  }
  function start() {
    var solo = document.body.dataset.mode;
    if (solo) {
      document.body.classList.add('solo');
      var host = document.createElement('main'); document.body.append(host);
      var r = new Reader(host, solo, false);
      r.fit = function () { r.s.opts.framed = window.innerWidth > 600; document.body.classList.toggle('framed', r.s.opts.framed); };
      readers.push(r);
    } else {
      controls(document.getElementById('controls'));
      Object.keys(MODES).forEach(function (k) {
        var m = MODES[k], card = document.createElement('article'); card.className = 'card';
        card.innerHTML = '<div class="slot"><div></div></div><h2></h2><p></p><p></p><p></p><a href="timing-' + k + '.html">Open full screen</a>';
        card.querySelector('h2').textContent = m.title;
        var p = card.querySelectorAll('p'); p[0].textContent = m.feel; p[1].textContent = 'Ending: ' + m.end; p[2].textContent = 'Trade-off: ' + m.cost;
        document.querySelector('.grid').append(card);
        var slot = card.firstChild, r = new Reader(slot.firstChild, k, true);
        r.s.host.style.cssText = 'width:402px;height:874px';
        r.fit = function () { var z = Math.min(1, card.clientWidth / 402); slot.style.width = 402 * z + 'px'; slot.style.height = 874 * z + 'px'; r.s.host.style.transform = 'scale(' + z + ')'; };
        readers.push(r);
      });
    }
    window.addEventListener('keydown', function (e) {
      if (/^(SELECT|INPUT)$/.test(e.target.tagName)) return;
      var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (d) { e.preventDefault(); readers.forEach(function (r) { r.go(d); }); }
    });
    var w = window.innerWidth;
    window.addEventListener('resize', function () { if (window.innerWidth !== w) { w = window.innerWidth; openAll(); } });
    window.sattvicTiming = readers;
    document.fonts.load('30px "EB Garamond App"').then(openAll, openAll);
  }
  start();
})();
