/* Lesson-progress wheel prototypes. Plain script, works from file://.
 *
 * CONVENTION: on verse i of n (counting from 1), p = i / n.
 *   lit arc        = p * 360 degrees, clockwise from 12 o'clock
 *   wheel rotation = p * 360 degrees, clockwise
 * So the circle is complete on the last verse, and a one-verse lesson is
 * complete from the start. One number (p) drives both, so they can't drift.
 * Because both run clockwise from the top, the leading tip of the light always
 * rides on the same point of the wheel, as if the wheel were drawing it out.
 */
(function () {
  'use strict';

  // Text copied from Shared/Resources/verses-formatted.json
  var LESSONS = [
    { name: '6.10 to 6.14 (5 verses)', verses: [
      ['6.10', 'Let the yogi constantly strive to keep the mind steady, remaining in solitude, alone, with the body and mind controlled, and free from hope and greed.'],
      ['6.11', 'In a clean spot, having established a firm seat of his own, neither too high nor too low, made of cloth, skin, and kusha grass layered one over the other.'],
      ['6.12', 'There, having made the mind one-pointed, with the actions of the mind and senses controlled, let him, seated on the seat, practice Yoga for the purification of the self.'],
      ['6.13', 'Let him firmly hold his body, head, and neck erect and still, gazing at the tip of his nose without looking around.'],
      ['6.14', 'Serene-minded, fearless, firm in the vow of a Brahmachari, having controlled their mind, thinking of Me and balanced in mind, let them sit, having Me as their supreme goal.']] },
    { name: '2.47 to 2.48 (2 verses)', verses: [
      ['2.47', 'Your right is only to work, but not to its results; do not let the results of action be your motive, nor let your attachment be to inaction.'],
      ['2.48', 'Perform action, O Arjuna, being steadfast in Yoga, abandoning attachment and balanced in success and failure; evenness of mind is called Yoga.']] },
    { name: '5.18 (1 verse)', verses: [
      ['5.18', 'Sages look with an equal eye on a Brahmana endowed with learning and humility, on a cow, an elephant, a dog, and even an outcaste.']] }
  ];

  LESSONS.push.apply(LESSONS, [{"name": "4.16 to 4.18 (3 verses, uneven lengths)", "verses": [["4.16", "What is action? What is inaction? Even the wise are confused about this. Therefore, I shall teach you the nature of action and inaction, by knowing which you will be liberated from the evil of Samsara, the wheel of birth and death."], ["4.17", "For verily, the true nature of action enjoined by the scriptures should be known, as well as that of forbidden or unlawful action, and of inaction; the nature of action is hard to understand."], ["4.18", "He who sees inaction in action and action in inaction, he is wise among men; he is a yogi and performer of all actions."]]}, {"name": "5.1 to 5.6 (6 verses, most verses)", "verses": [["5.1", "Arjuna said, \"O Krishna, you praise renunciation of actions and also yoga. Please tell me conclusively which is better of the two.\""], ["5.2", "The Blessed Lord said, \"Renunciation and the Yoga of action both lead to the highest bliss; but of the two, the Yoga of action is superior to the renunciation of action.\""], ["5.3", "He should be known as a perpetual Sannyasi who neither hates nor desires; for, free from the pairs of opposites, O mighty-armed Arjuna, he is easily freed from bondage."], ["5.4", "Children, not the wise, speak of knowledge and the Yoga of action, or the performance of action, as though they are distinct and different; he who is truly established in one, obtains the fruits of both."], ["5.5", "That place which is reached by the Sankhyas or the Jnanis is also reached by the Yogis (Karma Yogis). He who sees knowledge and the performance of action (Karma Yoga) as one, sees truly."], ["5.6", "But, O mighty-armed Arjuna, renunciation is hard to attain without Yoga; the sage who is in harmony with Yoga quickly goes to Brahman."]]}, {"name": "15.3 to 15.5 (3 verses, longest verse in the lessons)", "verses": [["15.3", "Its form is not perceived here as such, nor its end, origin, foundation, or resting place; having cut asunder this firmly rooted peepul tree with the strong axe of non-attachment."], ["15.4", "Then, that goal should be sought for, to which, having gone, none returns again. I seek refuge in that Primeval Purusha, from whence streamed forth the ancient activity or energy."], ["15.5", "Free from pride and delusion, victorious over the evil of attachment, dwelling constantly in the Self, their desires having completely turned away, freed from the pairs of opposites known as pleasure and pain, they, the undeluded, reach the eternal goal."]]}]);
  // The longest verse in the whole book sets the size when the wheel is the same in every lesson.
  var LONGEST = ["11.37", "And why should they not, O great Soul, bow to Thee Who art greater than all else, the primal cause even of the Creator (Brahma), O Infinite Being, O Lord of the gods, O Abode of the universe; Thou art the imperishable, the Being, the non-being, and That which is supreme—that which is beyond the Being and the non-being."];

  var VARIANTS = {
    a: { title: 'A. Seal', feel: 'A small, quiet mark above the toolbar that you notice only when you look for it.',
         trade: 'It is the easiest to live with but also the easiest to miss, and the wheel\u2019s fine detail nearly disappears at this size.' },
    b: { title: 'B. Halo', feel: 'The verse sits inside a great, faint wheel, so turning a page feels like turning the whole screen.',
         trade: 'The lines have to fade out around the words, so the rim shows small gaps beside the widest lines.' },
    c: { title: 'C. Beads', feel: 'A ring at the top with one bead of light per verse, so you can count what is left at a glance.',
         trade: 'It reads more like a step counter than one growing light, and long lessons would make the beads very short.' },
    d: { title: 'D. Lamp', feel: 'The wheel itself wakes up: its rim fills, and each spoke lights as it turns past the top.',
         trade: 'It is the richest to watch but asks for the most room and attention below the verse.' },
    e: { title: 'Top, stays', feel: 'One rim step per verse, with the spokes filling in as the wheel turns. The verse sits below it.',
         trade: 'You see your progress before you read, and it stays clear of your thumb.' },
    f: { title: 'Bottom, stays', feel: 'The same wheel under the verse, just above the toolbar.',
         trade: 'The verse comes first and progress second, but your thumb can cover the wheel as you tap.' },
    g: { title: 'Top, fades', base: 'e', feel: 'Shows when the lesson opens and on every page turn, then fades so only the verse is left.',
         trade: 'It is the calmest to read, but the space above the verse stays empty so the words never move.' },
    h: { title: 'Bottom, fades', base: 'f', feel: 'The same fading wheel, under the verse.',
         trade: 'The empty space sits below the verse, where it looks most natural, but the turn is easier to miss.' }
  };

  var NS = 'http://www.w3.org/2000/svg', RAD = Math.PI / 180, uid = 0;
  function el(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function easeInOut(t) { return t * t * (3 - 2 * t); }

  /* The wheel from OnboardingMandalaView.swift, in its own units (outer ring r = 90,
   * centre 0,0). `weight` multiplies every stroke by the same amount and nothing else;
   * 1 = the Swift stroke widths exactly. Returns the 8 spoke+circle pairs. */
  function drawWheel(parent, weight) {
    var w = weight || 1, spokes = [];
    function ring(x, y, r, sw, into) { return el('circle', { cx: x, cy: y, r: r, 'stroke-width': sw * w }, into || parent); }
    ring(0, 0, 90, 0.5);
    ring(0, 0, 75, 0.3);
    for (var i = 0; i < 8; i++) {
      var a = i * 45 * RAD, c = Math.cos(a), s = Math.sin(a), g = el('g', {}, parent);
      ring(c * 50, s * 50, 8, 0.3, g);
      el('line', { x1: 0, y1: 0, x2: c * 70, y2: s * 70, 'stroke-width': 0.2 * w }, g);
      spokes.push(g);
    }
    ring(0, 0, 30, 0.4);
    ring(0, 0, 15, 0.3);
    for (i = 0; i < 6; i++) { a = i * 60 * RAD; ring(Math.cos(a) * 20, Math.sin(a) * 20, 3, 0.2); }
    return spokes;
  }

  /* Arc from angle a0 to a1 (degrees, clockwise from 12 o'clock). Handles a full turn. */
  function arcPath(r, a0, a1) {
    if (a1 - a0 < 0.01) return '';
    function pt(a) { return (r * Math.sin(a * RAD)).toFixed(4) + ' ' + (-r * Math.cos(a * RAD)).toFixed(4); }
    var mid = (a0 + a1) / 2, arc = 'A' + r + ' ' + r + ' 0 0 1 ';
    return 'M' + pt(a0) + arc + pt(mid) + arc + pt(a1);
  }

  var ICON = {
    mark: '<svg viewBox="0 0 26 26"><path d="M6.5 2.5h13a1.5 1.5 0 0 1 1.500 1.500v19.500l-8-7-8 7V4a1.500 1.500 0 0 1 1.500-1.500z"/></svg>',
    bubble: '<svg viewBox="0 0 26 26"><path d="M5 3h16a3 3 0 0 1 3 3v10a3 3 0 0 1-3 3h-8l-5 4.500V19H5a3 3 0 0 1-3-3V6a3 3 0 0 1 3-3z"/><path d="M8.500 12.800c1.600-.6 2.400-1.900 2.400-3.900H8.300v2.300h2.400M15 12.800c1.600-.6 2.400-1.900 2.400-3.900h-2.600v2.300h2.400"/></svg>',
    share: '<svg viewBox="0 0 26 26"><path d="M9 9.500H5.500V24h15V9.500H17M13 16V2M8.500 6 13 1.700 17.500 6"/></svg>',
    book: '<svg viewBox="0 0 26 26"><path d="M13 6c-3-2.500-7-2.500-11-1.500v15.500c4-1 8-1 11 1.500 3-2.500 7-2.500 11-1.500V4.500C20 3.500 16 3.500 13 6zM13 6v15.500"/></svg>',
    guide: '<svg viewBox="0 0 26 26"><path d="M10.500 6.500c.8 5 2.700 6.900 7.700 7.700-5 .8-6.900 2.700-7.700 7.700-.8-5-2.700-6.900-7.700-7.700 5-.8 6.900-2.700 7.700-7.700zM19.500 2.500c.4 2.600 1.400 3.600 4 4-2.600.4-3.600 1.400-4 4-.4-2.600-1.400-3.600-4-4 2.600-.4 3.600-1.400 4-4z"/></svg>',
    tune: '<svg viewBox="0 0 26 26"><path d="M3 8h10M19 8h4M3 18h4M13 18h10"/><circle cx="16" cy="8" r="3"/><circle cx="10" cy="18" r="3"/></svg>'
  };

  /* ---------- one reading screen ---------- */
  function Screen(host, variant, opts) {
    var self = this;
    this.v = VARIANTS[variant].base || variant; this.fades = !!VARIANTS[variant].base; this.opts = opts || {};
    host.className = 'screen';
    host.tabIndex = 0;
    host.setAttribute('role', 'group');
    this.host = host;
    host.innerHTML = '<div class="pages"></div>' +
      '<div class="bar top"><i aria-hidden="true">' + ICON.book + '</i>' +
      (this.opts.onTune ? '<button class="tune" aria-label="Prototype settings">' + ICON.tune + '</button>' : '<i aria-hidden="true">' + ICON.guide + '</i>') + '</div>' +
      '<div class="bar bottom"><button class="mark" aria-label="Bookmark" aria-pressed="false">' + ICON.mark + '</button>' +
      '<button aria-label="Explain">' + ICON.bubble + '</button><button aria-label="Share">' + ICON.share + '</button></div>';
    this.pages = host.querySelector('.pages');
    this.svg = el('svg', { 'class': 'wheel', fill: 'none', 'aria-hidden': 'true' });
    host.insertBefore(this.svg, this.pages);
    if (this.opts.onTune) host.querySelector('.tune').addEventListener('click', this.opts.onTune);
    var mark = host.querySelector('.mark');
    mark.addEventListener('click', function () {
      mark.setAttribute('aria-pressed', String(host.classList.toggle('saved')));
    });

    // Tap left/right half, or swipe. Buttons keep their own taps.
    var start = null;
    host.addEventListener('pointerdown', function (e) {
      start = e.target.closest('button') ? null : { x: e.clientX, y: e.clientY };
    });
    host.addEventListener('pointercancel', function () { start = null; });
    host.addEventListener('pointerup', function (e) {
      if (!start) return;
      var dx = e.clientX - start.x, dy = e.clientY - start.y, box = host.getBoundingClientRect();
      start = null;
      if (Math.abs(dx) > 35 && Math.abs(dx) > Math.abs(dy)) self.opts.onFlip(dx < 0 ? 1 : -1);
      else if (Math.abs(dx) < 10 && Math.abs(dy) < 10) self.opts.onFlip(e.clientX - box.left > box.width / 2 ? 1 : -1);
    });
  }

  /* Where the wheel goes, and which part of the screen the words may use. Points, not CSS. */
  /* E and F: one wheel size and one text size for the whole lesson, set by its longest verse,
   * so nothing resizes or moves between flips. The wheel gives way first (90 down to 44), then the text. */
  Screen.prototype.fitLesson = function (L, safeTop, verses) {
    var rim = 1.17, gap = 22, self = this, hi = safeTop + 10, lo = L.H - 84;
    function tallest(size) {
      return Math.max.apply(null, (self.opts.same && self.opts.same() ? [LONGEST] : verses).map(function (v) {
        var pg = self.textBox(v, size), h = pg.offsetHeight; pg.remove(); return h;
      }));
    }
    L.size = 30;
    while (L.size > 20 && lo - hi - gap - tallest(L.size) < 2 * rim * 44) L.size--;
    L.R = clamp((lo - hi - gap - tallest(L.size)) / 2 / rim, 32, this.opts.rim ? this.opts.rim / 2 / rim : 78);
    L.cx = L.W / 2;
    var out = L.R * rim;
    if (this.v === 'e') { L.cy = hi + out; L.top = L.cy + out + gap; L.bottom = lo; }
    else { L.cy = lo - out; L.top = hi; L.bottom = L.cy - out - gap; }
    // A small wheel fits beside the header icons, so the verse keeps the app's own position when it can.
    if (!this.opts.rim) L.mid = clamp(L.mid, L.top, L.bottom);
  };
  Screen.prototype.textBox = function (verse, size) {
    var d = document.createElement('div');
    d.className = 'verse';
    d.innerHTML = '<p></p><div class="by"><b>Bhagavad Gita</b><span></span></div>';
    d.firstChild.textContent = verse[1]; d.firstChild.style.fontSize = size + 'px';
    d.lastChild.lastChild.textContent = verse[0];
    this.pages.appendChild(d);
    return d;
  };

  Screen.prototype.measure = function (verses) {
    var W = this.host.clientWidth, H = this.host.clientHeight, framed = this.opts.framed;
    var safeTop = framed ? 62 : 14, safeBottom = framed ? 34 : 10;
    var top = safeTop + 25, bottom = H - safeBottom - 25 - 144; // VerseView's own padding
    var L = { W: W, H: H, top: top, bottom: bottom, mid: (top + bottom) / 2, bar: framed ? 30 : -14 };
    if (this.v === 'a') { L.R = 32; L.cx = W / 2; L.cy = H - 135; L.bottom = Math.min(bottom, L.cy - L.R * 1.15 - 14); }
    if (this.v === 'b') { L.R = Math.min(W / 2 - 13, (bottom - top) / 2 + 20); L.cx = W / 2; L.cy = L.mid; }
    if (this.v === 'c') { L.R = clamp(H * 0.05, 32, 43); L.cx = W / 2; L.cy = safeTop + 10 + L.R * 1.16; L.top = L.cy + L.R * 1.16 + 18; }
    if (this.v === 'd') { L.R = clamp(H * 0.103, 60, 90); L.cx = W / 2; L.cy = H - 88 - L.R; L.bottom = Math.min(bottom, L.cy - L.R - 20); }
    if (this.v === 'e' || this.v === 'f') this.fitLesson(L, safeTop, verses);
    return L;
  };

  Screen.prototype.build = function (verses) {
    var n = verses.length, L = this.L = this.measure(verses), svg = this.svg, v = this.v, s = L.R / 90;
    this.n = n;
    this.host.querySelector('.bar.top').style.top = L.bar + 'px';
    svg.textContent = '';
    svg.setAttribute('viewBox', '0 0 ' + L.W + ' ' + L.H);
    this.holes = null;
    var root = el('g', {}, svg);
    if (v === 'b') {
      // Soft holes around each line of text, so no stroke ever competes with a word.
      var id = 'm' + (++uid), defs = el('defs', {}, svg);
      var f = el('filter', { id: id + 'f', filterUnits: 'userSpaceOnUse', x: 0, y: 0, width: L.W, height: L.H }, defs);
      el('feGaussianBlur', { stdDeviation: 7 }, f);
      var m = el('mask', { id: id, maskUnits: 'userSpaceOnUse', x: 0, y: 0, width: L.W, height: L.H }, defs);
      el('rect', { width: L.W, height: L.H, fill: '#fff' }, m);
      this.holes = el('g', { filter: 'url(#' + id + 'f)' }, m);
      // The bright rim gives way almost fully; the wheel is already faint, so it only dims.
      var m2 = el('mask', { id: id + 'w', maskUnits: 'userSpaceOnUse', x: 0, y: 0, width: L.W, height: L.H }, defs);
      el('rect', { width: L.W, height: L.H, fill: '#fff' }, m2);
      this.holes.id = id + 'h';
      el('use', { href: '#' + id + 'h', opacity: 0.45 }, m2);
      var wheelRoot = el('g', { mask: 'url(#' + id + 'w)' }, root);
      root = el('g', { mask: 'url(#' + id + ')' }, root);
    }
    var frame = { transform: 'translate(' + L.cx + ' ' + L.cy + ') scale(' + s + ')', stroke: 'var(--wheel)' };
    var g = el('g', frame, root), wheelIn = wheelRoot ? el('g', frame, wheelRoot) : g;
    // weight / opacity of the resting wheel, per scale
    var look = { a: [2.6, 0.5], b: [1, 0.3], c: [2, 0.42], d: [1.3, 0.34], e: [1.5, 0.36], f: [1.5, 0.36] }[v];
    if (this.opts.rim) look = [1.5 * Math.pow(78 / L.R, 0.7), 0.4]; // hairlines vanish at small sizes
    this.wheel = el('g', { 'class': 'turn', opacity: look[1] }, wheelIn);
    drawWheel(this.wheel, look[0]);

    this.litSpokes = null;
    var beads = v === 'c' || v === 'e' || v === 'f';
    if (v === 'd' || v === 'e' || v === 'f') { // a second, brighter copy of the spokes, revealed as they pass the top
      this.litWheel = el('g', { 'class': 'turn', opacity: 0.95 }, g);
      this.litSpokes = drawWheel(this.litWheel, 3.4);
      var keep = this.litSpokes;
      Array.prototype.slice.call(this.litWheel.childNodes).forEach(function (c) { if (keep.indexOf(c) < 0) c.remove(); });
    }

    var r = { a: 101, b: 90, c: 103, d: 90, e: 102, f: 102 }[v];
    var px = { a: 2, b: 2.6, c: 4, d: 3, e: 4, f: 4 }[v] / s * (this.opts.rim ? clamp(L.R / 60, 0.7, 1) : 1);     // lit stroke, in screen points
    this.r = r; this.segs = [];
    var parts = beads ? n : 1;
    var gap = parts > 1 ? Math.min(13, 360 / parts * 0.4) : 0; // degrees, includes the round caps
    var track = el('g', { 'stroke-width': beads ? px : px * 0.4, 'stroke-linecap': 'round', opacity: 0.2 }, g);
    var lit = el('g', { 'class': 'lit', 'stroke-width': px, 'stroke-linecap': 'round', stroke: 'var(--ink)', opacity: v === 'b' ? 0.8 : 1 }, g);
    for (var k = 0; k < parts; k++) {
      var a0 = 360 * k / parts + gap / 2, a1 = 360 * (k + 1) / parts - gap / 2;
      if (v === 'a' || beads) el('path', { d: arcPath(r, a0, a1) }, track);
      this.segs.push({ a0: a0, a1: a1, path: el('path', {}, lit) });
    }
  };

  /* Draw everything for progress p. The only place that touches arc and rotation. */
  Screen.prototype.draw = function (p) {
    var parts = this.segs.length, turn = p * 360;
    this.p = p;
    this.segs.forEach(function (sg, k) {
      var f = clamp(p * parts - k, 0, 1);
      if (f > 1 - 1e-9) f = 1;
      sg.path.setAttribute('d', arcPath(this.r, sg.a0, sg.a0 + (sg.a1 - sg.a0) * f));
    }, this);
    this.wheel.setAttribute('transform', 'rotate(' + turn + ')');
    if (this.litSpokes) {
      this.litWheel.setAttribute('transform', 'rotate(' + turn + ')');
      this.litSpokes.forEach(function (g, i) {
        // Degrees the wheel must turn before spoke i reaches 12 o'clock (spoke 6 starts there).
        var need = (270 - i * 45 + 360) % 360;
        g.setAttribute('opacity', clamp((turn - need) / 10, 0, 1));
      });
    }
  };

  Screen.prototype.page = function (verse) {
    var L = this.L, d = this.textBox(verse, 30), text = d.firstChild, by = d.lastChild;
    // Same rule as the app: 30pt, shrinking no further than 20pt.
    var size = L.size || 30;
    do { text.style.fontSize = size + 'px'; } while (d.offsetHeight > L.bottom - L.top && --size >= 20);
    var h = d.offsetHeight, y = clamp(L.mid - h / 2, L.top, Math.max(L.top, L.bottom - h));
    d.style.top = y + 'px';
    var pg = { el: d, by: by, size: size, hole: null };
    if (this.holes) {
      var box = this.host.getBoundingClientRect(), k = box.width / L.W;
      pg.hole = el('g', {}, this.holes); pg.byHole = el('g', {}, this.holes);
      var put = function (node, into) {
        var range = document.createRange(); range.selectNodeContents(node);
        Array.prototype.forEach.call(range.getClientRects(), function (q) {
          el('rect', { x: (q.left - box.left) / k - 9, y: (q.top - box.top) / k - 1, width: q.width / k + 18, height: q.height / k + 2, rx: 10, fill: '#000', opacity: 0.9 }, into);
        });
      };
      put(text, pg.hole); put(by.firstChild.firstChild, pg.byHole); put(by.lastChild.firstChild, pg.byHole);
    }
    return pg;
  };
  Screen.prototype.place = function (pg, x, fade) {
    // The verse slides; the attribution stays put and crossfades, as in VerseView.
    pg.el.style.transform = x ? 'translateX(' + x + 'px)' : '';
    pg.by.style.transform = x ? 'translateX(' + -x + 'px)' : '';
    pg.by.style.opacity = fade;
    if (pg.hole) { pg.hole.setAttribute('transform', 'translate(' + x + ' 0)'); pg.byHole.setAttribute('opacity', fade); }
  };
  Screen.prototype.drop = function (pg) {
    pg.el.remove();
    if (pg.hole) { pg.hole.remove(); pg.byHole.remove(); }
  };
  /* Fading wheels: visible while turning and for `hold` ms after it settles. The space it
   * leaves is kept, so the verse never shifts. */
  Screen.prototype.wake = function (turning, hold) {
    if (!this.fades) return;
    var svg = this.svg;
    clearTimeout(this.sleep);
    svg.style.transition = 'opacity .2s ease-out'; svg.style.opacity = 1;
    this.sleep = setTimeout(function () { svg.style.transition = 'opacity .9s ease-in-out'; svg.style.opacity = 0; }, turning + hold);
  };
  Screen.prototype.show = function (verses, i) {
    this.pages.textContent = '';
    this.build(verses);
    this.cur = this.page(verses[i]);
    this.draw((i + 1) / verses.length);
    this.label(verses, i);
  };
  Screen.prototype.label = function (verses, i) {
    this.host.setAttribute('aria-label', 'Verse ' + (i + 1) + ' of ' + verses.length + '. Use the arrow keys to turn.');
  };

  /* ---------- app: shared state, flips, hash, controls ---------- */
  function App(screens) {
    var app = this;
    this.screens = screens; this.lesson = 0; this.i = 0; this.theme = 'light'; this.dur = 800; this.busy = false;
    this.reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
    this.readHash();
    window.addEventListener('hashchange', function () { app.readHash(); app.refresh(); });
    window.addEventListener('keydown', function (e) {
      if (/^(SELECT|INPUT)$/.test(e.target.tagName) || document.querySelector('dialog[open]')) return;
      if (e.key === 'ArrowRight') { e.preventDefault(); app.flip(1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); app.flip(-1); }
    });
    window.addEventListener('resize', function () { app.refresh(); });
  }
  App.prototype.readHash = function () {
    var q = new URLSearchParams(location.hash.slice(1));
    this.lesson = clamp(parseInt(q.get('lesson'), 10) || 0, 0, LESSONS.length - 1);
    this.i = clamp((parseInt(q.get('v'), 10) || 1) - 1, 0, LESSONS[this.lesson].verses.length - 1);
    this.hold = q.has('hold') ? clamp(parseInt(q.get('hold'), 10) || 0, 0, 8000) : 2000;
    this.same = q.get('size') === 'same';
    this.theme = q.get('theme') === 'dark' ? 'dark' : 'light';
    this.dur = q.has('dur') ? clamp(parseInt(q.get('dur'), 10) || 0, 0, 5000) : 800;
  };
  App.prototype.hash = function () {
    return '#lesson=' + this.lesson + '&v=' + (this.i + 1) + '&theme=' + this.theme + '&dur=' + this.dur + (this.hold !== 2000 ? '&hold=' + this.hold : '') + (this.same ? '&size=same' : '');
  };
  App.prototype.sync = function () { // controls, links and URL
    var n = LESSONS[this.lesson].verses.length, h = this.hash();
    document.documentElement.dataset.theme = this.theme;
    try { history.replaceState(null, '', h); } catch (e) { /* some browsers refuse on file:// */ }
    document.querySelectorAll('[data-solo]').forEach(function (a) { a.href = a.dataset.solo + h; });
    if (this.ui) {
      this.ui.lesson.value = this.lesson;
      this.ui.theme.textContent = this.theme === 'dark' ? 'Switch to light' : 'Switch to dark';
      if (this.ui.hold) { this.ui.hold.value = this.hold / 1000; this.ui.holdOut.textContent = (this.hold / 1000).toFixed(1) + ' s'; }
      if (this.ui.size) this.ui.size.value = this.same ? 'same' : '';
      this.ui.dur.value = this.dur / 1000;
      this.ui.durOut.textContent = (this.dur / 1000).toFixed(1) + ' s';
      this.ui.where.textContent = 'Verse ' + (this.i + 1) + ' of ' + n + ', ' + Math.round((this.i + 1) / n * 100) + '% lit';
    }
  };
  App.prototype.refresh = function () { // jump, no animation; also cancels a running flip
    var app = this;
    this.run = (this.run || 0) + 1; this.busy = false;
    this.sync();
    var verses = LESSONS[this.lesson].verses, i = this.i;
    this.screens.forEach(function (s) { s.fit && s.fit(); s.show(verses, i); s.wake(0, app.hold); });
  };
  App.prototype.flip = function (dir) {
    var app = this, verses = LESSONS[this.lesson].verses, to = this.i + dir, n = verses.length;
    if (this.busy || to < 0 || to >= n) return;
    var p0 = (this.i + 1) / n, p1 = (to + 1) / n;
    this.i = to;
    if (!(this.reduced.matches || !this.dur)) this.screens.forEach(function (s) { s.wake(app.dur, app.hold); });
    if (this.reduced.matches || !this.dur) { this.refresh(); return; }
    this.busy = true;
    var run = this.run, t0 = null, dur = this.dur;
    this.sync();
    var next = this.screens.map(function (s) {
      var pg = s.page(verses[to]); s.place(pg, dir * s.L.W, 0); s.label(verses, to); return pg;
    });
    requestAnimationFrame(function step(now) {
      if (run !== app.run) return;
      if (t0 === null) t0 = now;
      var t = clamp((now - t0) / dur, 0, 1), e = easeInOut(t);
      app.screens.forEach(function (s, k) {
        s.place(s.cur, -dir * s.L.W * e, clamp(1 - e * 2, 0, 1));
        s.place(next[k], dir * s.L.W * (1 - e), clamp(e * 2 - 1, 0, 1));
        s.draw(t === 1 ? p1 : p0 + (p1 - p0) * e);
        if (t === 1) { s.place(next[k], 0, 1); s.drop(s.cur); s.cur = next[k]; }
      });
      if (t < 1) requestAnimationFrame(step); else app.busy = false;
    });
  };
  App.prototype.controls = function (host) {
    var app = this;
    host.className = 'controls';
    host.innerHTML = '<label>Lesson <select></select></label><button type="button"></button>' +
      '<label>Flip time <input type="range" min="0.2" max="2.4" step="0.1"><output></output></label><span aria-live="polite"></span>';
    var sel = host.querySelector('select');
    LESSONS.forEach(function (l, k) { sel.add(new Option(l.name, k)); });
    this.ui = { lesson: sel, theme: host.querySelector('button'), dur: host.querySelector('input'), durOut: host.querySelector('output'), where: host.querySelector('span') };
    sel.onchange = function () { app.lesson = +sel.value; app.i = 0; app.refresh(); };
    if (this.screens[0].v === 'e' || this.screens[0].v === 'f') {
      var size = document.createElement('label');
      size.innerHTML = 'Wheel size <select><option value="">Fits each lesson</option><option value="same">Same in every lesson</option></select>';
      host.insertBefore(size, host.children[1]);
      this.ui.size = size.lastChild;
      this.ui.size.onchange = function () { app.same = this.value === 'same'; app.refresh(); };
    }
    if (this.screens.some(function (s) { return s.fades; })) {
      var hold = document.createElement('label');
      hold.innerHTML = 'Fades after <input type="range" min="0.5" max="5" step="0.5"><output></output>';
      host.insertBefore(hold, host.lastElementChild);
      this.ui.hold = hold.children[0]; this.ui.holdOut = hold.children[1];
      this.ui.hold.oninput = function () { app.hold = this.value * 1000; app.sync(); app.screens.forEach(function (s) { s.wake(0, app.hold); }); };
    }
    this.ui.theme.onclick = function () { app.theme = app.theme === 'dark' ? 'light' : 'dark'; app.sync(); };
    this.ui.dur.oninput = function () { app.dur = Math.round(this.value * 1000); app.sync(); };
  };

  function start() {
    var solo = document.body.dataset.variant, app, flip = function (d) { app.flip(d); };
    if (solo) {
      document.body.classList.add('solo');
      document.title = 'Sattvic lesson wheel, ' + VARIANTS[solo].title;
      var host = document.createElement('main'), dlg = document.createElement('dialog');
      dlg.setAttribute('aria-label', 'Prototype settings');
      dlg.innerHTML = '<div></div>';
      document.body.append(host, dlg);
      var s = new Screen(host, solo, { onFlip: flip, onTune: function () { dlg.showModal(); }, same: function () { return app && app.same; } });
      s.fit = function () {
        s.opts.framed = window.innerWidth > 600;
        document.body.classList.toggle('framed', s.opts.framed);
      };
      dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
      app = new App([s]);
      app.controls(dlg.firstChild);
      var done = document.createElement('button'); done.textContent = 'Done'; done.onclick = function () { dlg.close(); };
      dlg.firstChild.append(done);
    } else {
      var grid = document.querySelector('.grid');
      app = new App((grid.dataset.variants || 'a b c d').split(' ').map(function (k) {
        var v = VARIANTS[k], card = document.createElement('article');
        card.className = 'card';
        card.innerHTML = '<div class="slot"><div></div></div><h2></h2><p></p><p></p><a data-solo="wheel-' + k + '.html">Open full screen</a>';
        card.querySelector('h2').textContent = v.title;
        var ps = card.querySelectorAll('p'); ps[0].textContent = v.feel; ps[1].textContent = 'Trade-off: ' + v.trade;
        grid.append(card);
        var slot = card.firstChild, s = new Screen(slot.firstChild, k, { framed: true, onFlip: flip, same: function () { return app && app.same; } });
        s.host.style.cssText = 'width:402px;height:874px';
        s.fit = function () {
          var scale = Math.min(1, card.clientWidth / 402);
          slot.style.width = 402 * scale + 'px'; slot.style.height = 874 * scale + 'px';
          s.host.style.transform = 'scale(' + scale + ')';
        };
        return s;
      }));
      app.controls(document.getElementById('controls'));
    }
    window.sattvicWheel = app; // for inspection and tests
    app.refresh();
    if (document.fonts && document.fonts.load) { // line breaks change once the real fonts arrive
      Promise.all([document.fonts.load('30px "EB Garamond App"'), document.fonts.load('18px "Source Sans App"')])
        .then(function () { app.refresh(); }, function () {});
    }
  }
  window.SattvicScreen = Screen;
  window.SATTVIC_LESSONS = LESSONS;
  if (document.body && document.body.dataset.page) return; // timing.js runs that page
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
