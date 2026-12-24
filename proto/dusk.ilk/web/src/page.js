// dusk's page: nine chapters around one photo and one program. core.js holds the program; this is what a reader sees and moves.
//
// One state (S); one way to change the program (edit); one frame that draws (frame). A chapter is {name, title, stage, make}: make()
// builds its nodes and returns [nodes, show], and show() brings them up to date from S. No node keeps a value of its own.

const $ = (s, r = document) => r.querySelector(s);
const clamp = (x, a, b) => Math.min(b, Math.max(a, x)), wait = (ms) => new Promise((r) => setTimeout(r, ms));
/** An element: h('p.try', {title: '…'}, 'text', node). `on` holds listeners; a null child is left out. */
function h(spec, at, ...kids) {
  const [tag, ...cls] = spec.split('.'), e = document.createElement(tag);
  if (cls.length) e.className = cls.join(' ');
  for (const [k, v] of Object.entries(at || {})) if (k === 'on') for (const [t, f] of Object.entries(v)) e.addEventListener(t, f); else if (v !== null && v !== false) e.setAttribute(k, v === true ? '' : v);
  e.append(...kids.flat().filter((x) => x !== null && x !== undefined && x !== false));
  return e;
}
/** Text with **bold** and `code` in it, as nodes. */
const rich = (s) => s.split(/(\*\*[^*]+\*\*|`[^`]+`)/).map((t) => (t.startsWith('**') ? h('b', null, t.slice(2, -2)) : t[0] === '`' ? h('code', null, t.slice(1, -1)) : t));
const p = (s, cls) => h(cls ? 'p.' + cls : 'p', null, rich(s));
const count = (n) => n.toLocaleString('en');
const ms = (t) => (t < 0.095 ? t.toFixed(2) : t < 9.95 ? t.toFixed(1) : String(Math.round(t))) + ' ms';
/** The smallest step of this browser's clock: 0.1 ms in Chromium, a whole one in Safari and Firefox, far more in a browser set against tracking, where
 *  this gives up waiting. A time below it reads 0, and says nothing but "less". */
const TICK = Math.min(...Array.from({ length: 4 }, () => { const t = performance.now(); let u = t, n = 0; while (u === t && n++ < 1e5) u = performance.now(); return u > t ? u - t : 100; }));
const WIDE = matchMedia('(min-width:1000px)');                    // page.css has the same number: two columns from here on
const ARROWS = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] };
const POINT = matchMedia('(hover: none)').matches ? 'Tap' : 'Point at';
const many = (n, one) => count(n) + ' ' + one + (n === 1 ? '' : 's');
const on = (d) => new Date(d + 'T12:00').toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });      // a record's date, as people write it
const list = (a) => (a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]);

// ---------------------------------------------------------------------------------------------------- the state
const fresh = () => JSON.parse(JSON.stringify(C.DRAFT));
const LOOP = 4;                                                    // the chapter about the loop
// beat and tick: how far the time has got in the two pictures of an order; line: how many Arm lines have run, from after the set-up on
const S = { ch: 1, p: fresh(), together: true, split: 0.36, at: [0.262, 0.285], turn: 0.46, beat: 2, tick: 2, line: 3, hot: null, show: null, look: 'blur', cells: C.cells(C.LOOKS.blur), strength: 1, dot: 5 * 32 + 9, brush: 1 };
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
/** Change the program, or anything else in the state, and draw it on the next refresh. */
const edit = (q) => { Object.assign(S.p, q); stale = true; ask(); };
const set = (q) => { Object.assign(S, q); ask(); };
/** Undo and Start over act on what the chapter shows: the neural chip's table there, the program everywhere else. */
const HELD = { program: ['p'], table: ['look', 'cells', 'strength'] }, past = { program: [], table: [] }, kind = () => (CHAPTERS[S.ch - 1].stage === 'dots' ? 'table' : 'program');
const as = (k = kind()) => JSON.stringify(HELD[k].map((x) => S[x])), START = { program: as('program'), table: as('table') };
const back = (s) => { JSON.parse(s).forEach((v, i) => { S[HELD[kind()][i]] = v; }); stale = true; ask(); };
/** How far the loop steps is chapter 4's own question. In every other chapter it steps by 4, so nothing there has to explain a broken photo. */
const here = (s) => (S.ch === LOOP ? s : s.replace(/"step":\d+/, '"step":4'));
/** Remember things as they stand, before a change. A drag calls this once, when it starts. */
const keep = () => { const q = past[kind()], s = as(); if (q[q.length - 1] !== s) q.push(s); };
const undo = () => { const q = past[kind()]; while (q.length) { const s = here(q.pop()); if (s !== as()) return back(s); } ask(); };

// ---------------------------------------------------------------------------------------------------- the machines
const M = new C.Machine();
const LAKE = { W: 960, H: 600, px: scene(960, 600), own: false };
let photo = LAKE;
let now = null, stale = true;
const size = () => photo.W * photo.H;

/** Assemble the program from its lines and hand it to the browser: what is on the page is what runs. */
function build() {
  const steps = C.wasmSteps(DATA, S.p), lines = steps.flatMap((s) => s.lines), { bytes, rows } = C.assemble(lines);
  now = { steps, lines, bytes, rows, run: M.load(bytes), key: JSON.stringify(S.p), published: bytes.length === DATA.published.length && DATA.published.every((x, i) => x === bytes[i]) };
  now.check = S.p.step === 4 ? M.check(now.run, S.p) : null;
}
/** The photo through a program, stopped at pixel `end`: the bytes, in the memory the program wrote. Notes how long it took, and for how many turns of the loop. */
function dusk(run, end = size()) {
  M.room(size() + 16); M.bytes.set(photo.px, C.BASE);
  const t = performance.now(); run(C.BASE, C.BASE + 4 * end); now.took = performance.now() - t; now.turns = Math.ceil(4 * end / S.p.step);
  return new Uint8ClampedArray(M.memory.buffer, C.BASE, 4 * size());
}
const cache = new Map();
const once = (key, f) => { if (!cache.has(key)) { if (cache.size > 40) cache.clear(); cache.set(key, f()); } return cache.get(key); };

const LESS = { [C.LIGHT]: (q) => ({ ...q, off: [...q.off, C.LIGHT] }), [C.TINT]: (q) => ({ ...q, off: [...q.off, C.TINT] }), [C.STOP.name]: (q) => ({ ...q, stop: false }) };
/** What a step does to this photo: run the program without it, and see which pixels would be other pixels. */
const without = (name) => once(now.key + name + photo.own + photo.H, () => {
  const whole = (d) => new Uint32Array(d.buffer, d.byteOffset, d.length / 4), a = whole(dusk(now.run).slice()), b = whole(dusk(M.load(C.assemble(C.wasmSteps(DATA, LESS[name](S.p)).flatMap((s) => s.lines)).bytes)));
  const img = new ImageData(photo.W, photo.H), out = whole(img.data), [HIT, REST] = whole(Uint8ClampedArray.of(64, 235, 255, 160, 0, 0, 0, 110)); let n = 0;
  for (let i = 0; i < a.length; i++) { const hit = a[i] !== b[i]; n += hit; out[i] = hit ? HIT : REST; }
  return { n, img };
});

/** Does this program leave a flat patch: more than a hundredth of the photo, in eight shades or more by day, that now sits at the most each colour can
 *  reach? It looks at every seventh pixel, because it is asked on every frame of a drag. */
const flat = (q) => once('flat' + JSON.stringify(q) + photo.own + photo.H, () => {
  const at = [0, 1, 2].map((c) => { const top = C.says(q, 255, c); return Array.from({ length: 256 }, (_, v) => v < 255 && C.says(q, v, c) === top); }), d = photo.px, kinds = new Set(); let n = 0;
  for (let i = 0; i < d.length; i += 28) if (at[0][d[i]] && at[1][d[i + 1]] && at[2][d[i + 2]]) { n++; if (kinds.size < 8) kinds.add(d[i] << 16 | d[i + 1] << 8 | d[i + 2]); }
  return n > size() / 700 && kinds.size > 7;
});

const T = new C.Machine(), times = new Map();
/** Milliseconds for one run over `n` pixels on this machine: warm it up, then the middle of five samples of 8 ms or more. */
async function time(key, bytes, n) {
  if (times.has(key)) return times.get(key);
  T.room(n + 16);
  for (let o = 0; o < 4 * n; o += photo.px.length) T.bytes.set(photo.px.subarray(0, Math.min(photo.px.length, 4 * n - o)), C.BASE + o);
  const run = T.load(bytes), go = (k) => { const t = performance.now(); while (k--) run(C.BASE, C.BASE + 4 * n); return performance.now() - t; };
  let warm = 0, last = 0, turns = 0;
  while (warm < 80 || turns < 3) { last = go(1); warm += Math.max(last, 0.2); turns++; if (turns % 4 === 0) await wait(0); }
  const k = Math.max(1, Math.ceil(Math.max(8, 20 * TICK) / Math.max(last, 0.2))), got = [];
  for (let i = 0; i < 5; i++) { await wait(0); got.push(go(k) / k); }
  times.set(key, got.sort((a, b) => a - b)[2]);
  return times.get(key);
}

// ---------------------------------------------------------------------------------------------------- a number to take hold of
/** One number of the program. Drag it sideways, nudge it with the arrow keys, or press Enter and type. */
function number({ get, put, min = 0, max, step = 0.01, px = 2, name, cls, whole, hot, home }) {
  const text = () => (whole ? String(get()) : C.num(get())), e = h('span.grip' + (cls ? '.' + cls : ''), { tabindex: 0, role: 'slider', 'aria-label': name, 'aria-valuemin': min, 'aria-valuemax': max, title: 'Drag sideways, use the arrow keys, or press Enter and type' });
  const to = (v) => put(clamp(whole ? Math.round(v) : +v.toFixed(3), min, max)), glow = (on) => { if (hot !== undefined) set({ hot: on ? hot : null }); };
  let held = null;                                                // while dragging: where the pointer was, the value before rounding, and at the start
  e.addEventListener('pointerdown', (ev) => { if (ev.button || typing()) return; ev.preventDefault(); e.focus({ preventScroll: true }); e.setPointerCapture(ev.pointerId); keep(); held = { x: ev.clientX, v: get(), from: get() }; e.classList.add('held'); S.held = true; });
  e.addEventListener('pointermove', (ev) => {
    if (!held) return;
    held.v = clamp(held.v + (ev.clientX - held.x) * step / px * (ev.shiftKey ? 0.1 : 1), min, max); held.x = ev.clientX; to(held.v);      // at an end, turning back answers at once
  });
  const drop = (back) => { if (!held) return; if (back) to(held.from); held = null; S.held = false; S.show = null; e.classList.remove('held'); stale = true; ask(); };
  e.addEventListener('pointerup', () => drop()); e.addEventListener('pointercancel', () => drop(true)); e.addEventListener('lostpointercapture', () => drop());
  e.addEventListener('pointerenter', () => glow(true)); e.addEventListener('pointerleave', () => { if (document.activeElement !== e) glow(false); });
  e.addEventListener('focus', () => glow(true)); e.addEventListener('blur', () => glow(false));
  const typing = () => e.querySelector('input');
  function type() {
    const i = h('input', { type: 'text', inputmode: 'decimal', 'aria-label': name, value: text() }); let over = false;
    const done = (ok) => { if (over) return; over = true; const v = parseFloat(i.value.replace(',', '.')); i.remove(); e.textContent = text(); if (ok && Number.isFinite(v)) { keep(); to(v); } e.focus(); };
    i.addEventListener('keydown', (ev) => { ev.stopPropagation(); if (ev.key === 'Enter') done(true); else if (ev.key === 'Escape') done(false); });
    i.addEventListener('blur', () => done(true));
    e.textContent = ''; e.append(i); i.focus(); i.select();
  }
  e.addEventListener('dblclick', type);
  e.addEventListener('keydown', (ev) => {
    if (typing()) return;
    if (ev.key === 'Escape' && held) { drop(true); return; }
    const by = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1, PageUp: 10, PageDown: -10 }[ev.key];
    if (by) { keep(); to(get() + by * (whole ? 1 : 5 * step) * (ev.shiftKey ? 0.2 : 1)); } else if (ev.key === 'Home' && home !== undefined) { keep(); to(home); } else if (ev.key === 'Enter' || /^[\d.]$/.test(ev.key)) { type(); if (ev.key !== 'Enter') typing().value = ''; else ev.preventDefault(); return; } else return;
    ev.preventDefault();
  });
  e.show = () => { if (!typing() && e.textContent !== text()) { e.textContent = text(); e.setAttribute('aria-valuenow', get()); } };
  e.show();
  return e;
}
const RGB = ['red', 'green', 'blue', 'opacity'], LANE = 'RGBA';
const light = (i) => number({ name: 'light, ' + RGB[i], cls: LANE[i], max: 4, hot: 'light' + i, home: C.PUBLISHED.light[i], get: () => S.p.light[i], put: (v) => edit({ light: S.p.light.map((x, k) => (S.together || k === i ? v : x)) }) });
const tint = (i) => number({ name: 'tint, ' + RGB[i], cls: LANE[i], max: 2, px: 3, hot: 'tint' + i, home: C.PUBLISHED.tint[i], get: () => S.p.tint[i], put: (v) => edit({ tint: S.p.tint.map((x, k) => (k === i ? v : x)) }) });
const pace = () => number({ name: 'bytes to the next pixel', whole: true, min: 1, max: 64, step: 1, px: 14, home: 4, get: () => S.p.step, put: (v) => edit({ step: v }) });

// ---------------------------------------------------------------------------------------------------- the program on the page
const WHY = {
  'pick up one pixel': 'its place is needed twice',
  'make room above 255': 'a byte has none',
  [C.LIGHT]: 'above 1 is brighter',
  [C.STOP.name]: 'cut what is above',
  [C.TINT]: 'below 1 is darker',
  round: 'back to whole numbers',
  'pack into four bytes': 'and stop at 255',
  'put it back': 'over the old pixel',
  'next pixel': 'move on, and if this is not the end, go round again',
};
/** What the program's numbered boxes hold, and the two lines that look like one line too many. */
const BOXES = ['this pixel’s place', 'the end of the photo', 'the spare box'], TWICE = ['put this pixel’s place on the pile, for later: the pixel goes back there', 'and once more, to pick the pixel up now'];
const closing = (l) => /^\s*(end|\))$/.test(l);
const LABEL = (l) => /^L\d+:$/.test(l);
/** A line of code. Pointing at it, or tapping it, says in words what it does. */
const line = (isa, s, nums, words) => {
  const e = h('span.l', { 'data-isa': isa, 'data-words': words });
  if (!nums) { e.textContent = s.replace(/^ {8}/, ''); return e; }
  const head = /^\s*(.*?(?:f32x4|i32\.const) )/.exec(s)[1], tail = / 1\.0$/.test(s) ? ' 1.0' : '';
  e.append(head, ...nums.flatMap((n, i) => (i ? [' ', n] : [n])), tail);
  return e;
};
/** The four numbers a step leaves, as bars on one scale: 0 to 510, with 255 marked. */
function values() {
  const v = LANE.split('').map((c) => h('span.v.' + c, null, h('span'), h('i'))), e = h('div.vals', null, v);
  e.show = (four, before) => four.forEach((x, i) => {
    v[i].firstChild.textContent = Math.abs(x - Math.round(x)) < 0.005 ? String(Math.round(x)) : x.toFixed(1); v[i].lastChild.style.setProperty('--v', x / 510);
    v[i].className = 'v ' + LANE[i] + (x > 255.5 ? ' over' : before && Math.abs(before[i] - x) < 0.005 ? ' same' : '');
  });
  return e;
}
/** The program, a step a row. open: the steps shown with their lines (the others fold into one row); walk: with the chosen pixel after
 *  each step; cut: with a way to take a step out and to see which pixels it changes. */
function program({ open, walk, cut, link }) {
  const root = readable(h('div.prog')); let shape = null, nums = [], rows = [], at = null;      // at: the step whose button was just pressed; the rows are made anew, and the keyboard stays there
  function make() {
    root.textContent = ''; nums = []; rows = [];
    if (walk) root.append(h('div.scale', { 'aria-hidden': true }, LANE.split('').map((c, i) => h('b.' + c, null, RGB[i]))));
    const all = C.wasmSteps(DATA, { ...S.p, off: [], stop: S.p.stop || cut }), gone = (n) => (n === C.STOP.name ? !S.p.stop : S.p.off.includes(n));
    let fold = null;
    const away = (lines, name) => {                               // plumbing: folded with its line count, one press away
      if (!fold) { fold = { names: [], n: 0, code: h('div.code'), head: h('summary') }; root.append(h('details.fold', null, fold.head, fold.code)); }
      if (!fold.names.includes(name)) fold.names.push(name);
      fold.n += lines.length; fold.code.append(...lines.map((l) => line('wasm', l)));
      fold.head.textContent = fold.names.join(', ') + ' (' + many(fold.n, 'line') + ')';
    };
    for (const s of all) {
      if (!open(s.name)) { away(s.lines, WHY[s.name] ? s.name : 'setting up'); continue; }
      fold = null;
      if (gone(s.name) && !cut) continue;
      const out = gone(s.name), of = { [C.LIGHT]: light, [C.TINT]: tint }[s.name], ns = of && !out ? [0, 1, 2].map(of) : s.name === 'next pixel' ? [pace()] : null;
      if (ns) nums.push(...ns);
      const vals = walk && !out ? values() : null, e = h('div.step' + (of ? '.nums' : '') + (out ? '.gone' : ''), null,
        h('div.name', null, h('span', null, s.name, ' ', h('span.why', null, cut && of ? '' : WHY[s.name] || ''))), h('div.code', null, s.lines.filter((l) => !closing(l)).map((l, i) => line('wasm', l, ns && /f32x4 [\d.]|i32\.const \d/.test(l) ? ns : null, s.name === 'pick up one pixel' && TWICE[i]))), vals || (walk && h('div.vals')));      // without numbers the column stays, and so does the button under the hand
      if (cut && LESS[s.name]) {
        const look = (on) => () => { if (!out && S.show !== (on ? s.name : null)) set({ show: on ? s.name : null }); };
        // a real move only: after a change the browser sends one for the row that slid under a hand at rest, and that would hide the result
        e.addEventListener('pointermove', (ev) => { if (ev.movementX || ev.movementY) look(true)(); }); e.addEventListener('pointerleave', look(false));
        e.addEventListener('click', (ev) => { if (!ev.target.closest('button,.grip')) look(true)(); });
        e.addEventListener('focusin', (ev) => { if (ev.target.matches('.cut:focus-visible')) look(true)(); }); e.addEventListener('focusout', look(false));      // the keyboard points by coming to the button
        e.firstChild.append(h('button.btn.cut', { on: { click: () => { keep(); S.show = null; at = s.name; edit(s.name === C.STOP.name ? { stop: out } : { off: out ? S.p.off.filter((x) => x !== s.name) : [...S.p.off, s.name] }); } } }, out ? 'Restore it' : 'Take it out'));
      }
      if (link && s.name === C.LIGHT) e.firstChild.append(link);
      root.append(e); rows.push({ name: s.name, e, vals });
      if (s.lines.some(closing)) away(s.lines.filter(closing), 'closing up');
    }
    if (at) { rows.find((r) => r.name === at)?.e.querySelector('.cut')?.focus({ preventScroll: true }); S.show = null; }      // and what the change did comes before what the step does
    at = null;
  }
  const show = () => {
    const is = JSON.stringify([S.p.stop, S.p.off, open(C.LIGHT) || S.p.light, open(C.TINT) || S.p.tint]);      // a folded line has no number to take hold of, so it is written anew
    if (is !== shape) { shape = is; make(); }
    nums.forEach((n) => n.show());
    for (const r of rows) r.e.classList.toggle('lit', S.show === r.name);
    if (!walk) return;
    const { trail, out } = trace();
    let before = null;
    for (const r of rows) if (r.vals) { const own = trail.filter((t) => t.step === r.name), four = own.length ? own[own.length - 1].four : out; r.vals.show(four, before); before = four; }
  };
  return [root, show];
}
const place = () => [Math.floor(clamp(S.at[0], 0, 0.9999) * photo.W), Math.floor(clamp(S.at[1], 0, 0.9999) * photo.H)];
const pixel = () => { const [x, y] = place(), i = 4 * (y * photo.W + x); return [...photo.px.subarray(i, i + 4)]; };
/** The chosen pixel's way through the program. */
let traced = ['']; const trace = () => { const px = pixel(), key = now.key + px; if (traced[0] !== key) traced = [key, C.walk(M, now.steps, px)]; return traced[1]; };
/** The steps this program takes a pixel through: [short name, what it does to a number, given the number, its colour and what it was at the start]. */
const moves = () => [['pick up', (v) => v], ...(S.p.off.includes(C.LIGHT) ? [] : [['light', (v, c) => v * [...S.p.light, 1][c]]]), ...(S.p.stop ? [['stop', (v) => Math.min(255, v)]] : []),
  ...(S.p.off.includes(C.TINT) ? [] : [['tint', (v, c) => v * [...S.p.tint, 1][c]]]), ['round', (_, c, v) => C.says(S.p, v, c)]];
/** Four numbers -> what they are after each of those steps. */
const course = (px) => { let v = px; return moves().map(([, f]) => (v = v.map((x, c) => f(x, c, px[c])))); };

// ---------------------------------------------------------------------------------------------------- pieces the chapters share
/** Every byte of the program. The numbers' own bytes are underlined, and lit while you hold the number. */
function hex() {
  const root = h('div.hex', { role: 'img', 'aria-label': 'All the bytes of the program' }); let cells = [];
  return [root, () => {
    if (cells.length !== now.bytes.length) { cells = [...now.bytes].map(() => h('i')); root.replaceChildren(...cells); }
    const mine = {};
    let row = 0;
    for (const s of now.steps) {
      const k = { [C.LIGHT]: 'light', [C.TINT]: 'tint' }[s.name];
      if (k) for (let i = 0; i < 3; i++) for (let b = 0; b < 4; b++) mine[now.rows[row].at + 2 + 4 * i + b] = [LANE[i], k + i];      // two bytes name the instruction, then come its numbers
      row += s.lines.length;
    }
    cells.forEach((c, i) => { const t = now.bytes[i].toString(16).padStart(2, '0'), m = mine[i], cls = m ? m[0] + (S.hot === m[1] || (S.hot && S.together && S.hot.startsWith('light') && m[1].startsWith('light')) ? ' hot' : '') : ''; if (c.textContent !== t) c.textContent = t; if (c.className !== cls) c.className = cls; });
  }];
}
const FRAME = 1000 / 60;
/** Times as bars on one scale, with a mark where one frame of a 60-a-second screen ends. rows() -> [[name, ms or null]]. */
function bars(rows, mark = true) {
  const root = h('div.bars', { role: 'status' });
  return [root, () => {
    const all = rows(), top = Math.max(mark ? 1.35 * FRAME : 0, ...all.map(([, t]) => (t || 0) * 1.12), 0.1);
    root.replaceChildren(...all.map(([name, t]) => h('div.tbar', null, h('span', null, name), h('div.t' + ((t || 0) / top > 0.72 ? '.far' : ''), { style: `--w:${(t || 0) / top};--f:${mark ? FRAME / top : -1}` }, h('i'), h('b', null, t ? ms(t) : 'timing it…')))),
      mark ? h('div.key', null, h('span'), h('span', { style: FRAME / top > 0.6 ? `text-align:right;padding-right:calc(${100 - 100 * FRAME / top}% + 6px)` : `padding-left:calc(${100 * FRAME / top}% + 6px)` }, 'one frame: 16.7 ms')) : '');
  }];
}
/** The same work in two orders, side by side, and a slider that lets time pass. work() -> { names: the steps, end, sides: [{ title, rows: [[{ style, text }]], labels, when }] },
 *  where when(row, step) is the moment that cell gets done. S[key] is the time. */
function orders(key, work) {
  const root = h('div.order'), ticks = h('input', { type: 'range', min: 0, 'aria-label': 'Time', on: { input: () => set({ [key]: +ticks.value }) } });
  return [h('div', null, root, ticks), () => {
    const { names, end, sides } = work(), t = Math.min(S[key], end); ticks.max = end; ticks.value = t;
    root.replaceChildren(...sides.map(({ title, rows, labels, when }) => h('div', null, p(title), h('div.cells' + (labels ? '.named' : ''), { style: `grid-template-columns:${labels ? '3.9em ' : ''}repeat(${names.length},1fr)` }, labels && h('span'), names.map((x) => h('span', null, x)),
      rows.flatMap((row, r) => [labels && h('span', null, labels[r]), ...row.map(({ style, text }, k) => (when(r, k) < t ? h('i.done', { style }, text) : h('i')))])))));
  }];
}
/** Several [nodes, show] and plain nodes -> one chapter's [nodes, show]. */
const page = (...parts) => [parts.map((q) => (Array.isArray(q) ? q[0] : q)).filter(Boolean), () => { for (const q of parts) if (Array.isArray(q)) q[1](); }];
/** A piece that belongs under the photo where there are two columns, and in the text where there is one. */
const aside = (e) => { if (!WIDE.matches) return e; $('#aside').append(e); return null; };
/** A paragraph whose text follows the state. */
const live = (f, cls, box) => { const e = h(cls ? 'p.' + cls : 'p', { role: 'status' }); let was; return [box ? h('div.' + box, null, e) : e, () => { const s = f(); if (s !== was) { was = s; e.hidden = !s; e.replaceChildren(...rich(s || '')); } }]; };
const btn = (text, click, at) => h('button.btn', { ...at, on: { click } }, text);
const PIXEL = (n) => WHY[n] && n !== 'next pixel';
function save(name, data, type) {
  const a = h('a', { href: URL.createObjectURL(new Blob([data], { type })), download: name }); a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
const copier = (label, text) => { const b = btn(label, async () => { try { await navigator.clipboard.writeText(text()); b.textContent = 'Copied'; } catch { b.textContent = 'The browser wouldn’t copy it'; } setTimeout(() => { b.textContent = label; }, 1600); }); return b; };

// ---------------------------------------------------------------------------------------------------- the graphics chip
class Gpu {
  constructor(canvas) {
    const gl = this.gl = canvas.getContext('webgl2', { antialias: false, premultipliedAlpha: false, powerPreference: 'high-performance' }); this.canvas = canvas; this.made = new Map();
    if (!gl) throw new Error('no WebGL2');
    const info = gl.getExtension('WEBGL_debug_renderer_info'); this.name = String(gl.getParameter(info ? info.UNMASKED_RENDERER_WEBGL : gl.RENDERER));
    this.soft = /swiftshader|llvmpipe|softpipe|software|basic render/i.test(this.name) || !document.createElement('canvas').getContext('webgl2', { failIfMajorPerformanceCaveat: true });      // a browser that hides the name still says no to this
    gl.bindVertexArray(gl.createVertexArray());
  }
  program(text) {
    if (this.made.has(text)) return this.made.get(text);
    const gl = this.gl, q = gl.createProgram();
    for (const [kind, src] of [[gl.VERTEX_SHADER, '#version 300 es\nvoid main() { gl_Position = vec4(gl_VertexID == 1 ? 3.0 : -1.0, gl_VertexID == 2 ? 3.0 : -1.0, 0.0, 1.0); }'], [gl.FRAGMENT_SHADER, text]]) {
      const s = gl.createShader(kind); gl.shaderSource(s, src); gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
      gl.attachShader(q, s); gl.deleteShader(s);
    }
    gl.linkProgram(q);
    if (this.made.size > 12) { for (const [t, o] of this.made) { gl.deleteProgram(o); this.made.delete(t); break; } }
    this.made.set(text, q);
    return q;
  }
  photo(px, W, H) {
    const gl = this.gl; if (this.tex) gl.deleteTexture(this.tex);
    this.tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, this.tex); gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA8, W, H);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(px.buffer, px.byteOffset, 4 * W * H));
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
  }
  /** `held`: while a number is dragged the numbers are handed over beside the program, because making a new one can take a frame or more. */
  draw(W, H, held) {
    const gl = this.gl, text = C.frag(DATA, S.p); if (this.canvas.width !== W || this.canvas.height !== H) { this.canvas.width = W; this.canvas.height = H; }
    let k = 0; const q = this.program(held ? text.replace('void main', 'uniform vec4 n[2];\nvoid main').replace(/\*= vec4\(.*\);/g, () => `*= n[${k++}];`) : text);
    gl.useProgram(q);
    if (held) gl.uniform4fv(gl.getUniformLocation(q, 'n'), [...(S.p.off.includes(C.LIGHT) ? [] : [...S.p.light, 1]), ...(S.p.off.includes(C.TINT) ? [] : [...S.p.tint, 1]), ...Array(8).fill(1)].slice(0, 4 * Math.max(k, 1)));
    gl.viewport(0, 0, W, H); gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  /** The picture the chip drew, first row on top. */
  read(W, H) {
    const gl = this.gl, b = new Uint8Array(4 * W * H), out = new Uint8Array(b.length); gl.readPixels(0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, b);
    for (let y = 0; y < H; y++) out.set(b.subarray(4 * W * y, 4 * W * (y + 1)), 4 * W * (H - 1 - y));
    return out;
  }
  /** Milliseconds for one picture of W × H: many, each drawn from the one before, then one pixel read back, which waits for the chip to finish.
   *  Two shortcuts would flatter the chip (an M1 took them, and looked ten times as fast). Pictures drawn over each other are skipped, all but the
   *  last. And a picture that has turned into one flat colour is squeezed small on its way to memory. So the numbers used here leave every byte as
   *  it is: the same work, and the photo stays a photo. */
  async time(W, H) {
    const key = 'gpu' + W + steps(); if (times.has(key)) return times.get(key);
    const gl = this.gl, px = new Uint8Array(4), day = new Uint8Array(photo.px.buffer, photo.px.byteOffset, photo.px.length), side = [0, 1].map(() => {
      const tex = gl.createTexture(), fb = gl.createFramebuffer(); gl.bindTexture(gl.TEXTURE_2D, tex); gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA8, W, H); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST);
      for (let y = 0; y < H; y += photo.H) for (let x = 0; x < W; x += photo.W) gl.texSubImage2D(gl.TEXTURE_2D, 0, x, y, photo.W, Math.min(photo.H, H - y), gl.RGBA, gl.UNSIGNED_BYTE, day);
      gl.bindFramebuffer(gl.FRAMEBUFFER, fb); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0); return { tex, fb };
    });
    const still = C.frag(DATA, { ...S.p, light: Array(3).fill(S.p.off.length ? 0.9999 : 1.6), tint: Array(3).fill(S.p.off.length ? 0.9999 : 0.6249) });
    const go = (k) => {
      gl.useProgram(this.program(still)); gl.viewport(0, 0, W, H); const t = performance.now();
      for (let i = 0; i < k; i++) { gl.bindFramebuffer(gl.FRAMEBUFFER, side[i & 1].fb); gl.bindTexture(gl.TEXTURE_2D, side[1 - (i & 1)].tex); gl.drawArrays(gl.TRIANGLES, 0, 3); }
      gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); const d = performance.now() - t;
      gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.bindTexture(gl.TEXTURE_2D, this.tex); return d;
    };
    let k = 1, d = go(1); while (d < Math.max(12, 20 * TICK) && k < 4096) { k *= 2; d = go(k); await wait(0); }
    const got = []; for (let i = 0; i < 5; i++) { got.push(go(k) / k); await wait(0); }
    side.forEach(({ tex, fb }) => { gl.deleteTexture(tex); gl.deleteFramebuffer(fb); }); times.set(key, got.sort((a, b) => a - b)[2]);
    return times.get(key);
  }
}
let gpu = null, gpuWhy = '';
function wakeGpu() { if (!gpu && !gpuWhy) try { gpu = new Gpu($('#gpu')); gpu.photo(photo.px, photo.W, photo.H); } catch (e) { gpuWhy = e.message; } return gpu; }

// ---------------------------------------------------------------------------------------------------- the chapters
const SIZES = [['this photo', null], ['Full HD', [1920, 1080]], ['4K', [3840, 2160]]];
const sized = (s) => (s ? s[0] * s[1] : size());
/** Which steps the program has: a time is good for these, whatever their numbers are. */
const steps = () => ' ' + S.p.stop + S.p.off;
/** Time the program on the processor (and, when asked, on the graphics chip) at three sizes, one after the other, while the page stays alive. */
async function timeAll(withGpu) {
  const here = () => S.ch + steps(), at = here(), key = steps(), bytes = C.assemble(C.wasmSteps(DATA, { ...S.p, step: 4 }).flatMap((s) => s.lines)).bytes;      // every pixel, however far the loop on the page steps
  for (const [name, s] of SIZES) { if (here() !== at) return; await time('cpu' + name + key, bytes, sized(s)); ask(); }
  if (withGpu) for (const [, s] of SIZES) { if (here() !== at) return; await gpu.time(...(s || [photo.W, photo.H])); ask(); }
}
/** Time it now, and again whenever a step has gone in or out. */
const timing = (withGpu) => { let was; return [null, () => { if (steps() !== was) { was = steps(); timeAll(withGpu); } }]; };
const cpuTime = (name) => times.get('cpu' + name + steps());
const gpuTime = (s) => times.get('gpu' + (s ? s[0] : photo.W) + steps());

/** What light and tint make of each colour, together. The two are named only while they are the finished program's, because that is what the words fit. */
function together() {
  const by = [0, 1, 2].map((c) => (S.p.off.includes(C.LIGHT) ? 1 : S.p.light[c]) * (S.p.off.includes(C.TINT) ? 1 : S.p.tint[c]));
  return `Together: ${by.map((x, c) => `${RGB[c]} × ${x.toFixed(2)}`).join(', ')}.` + (same(by, [0, 1, 2].map((c) => C.PUBLISHED.light[c] * C.PUBLISHED.tint[c])) ? ' Red ends up about a quarter stronger, green and blue about a quarter weaker.' : '');
}
/** Which numbers of the chosen pixel pass 255, and where. */
function passes() {
  const t = trace().trail.find((q) => q.four.some((x) => x > 255.5)); if (!t) return 'In this pixel no number passes 255.';
  const who = RGB.filter((_, i) => t.four[i] > 255.5); return `In this pixel ${list(who)} ${who.length > 1 ? 'pass' : 'passes'} 255 at “${t.step}”.`;
}
/** What chapter 3 says about the picture as it now is, not about which button was pressed. */
function verdict() {
  const still = flat(S.p), lost = flat({ ...S.p, stop: true, off: [] });      // lost: with every step in place something is flat, so one of them is to blame
  if ([0, 1, 2].every((c) => !C.says(S.p, 255, c))) return 'With these numbers the whole picture is black. Turn them up.';
  if (!S.p.stop && still) return 'That was the step. But with these numbers the bright places are flat again, because packing stops at 255 too. ' + (S.p.off.includes(C.TINT) ? 'Restore the tint.' : 'Turn the light down.');
  if (!S.p.stop && !lost) return 'That was the step. ' + (photo.own ? 'In your photo it hardly shows; the lake shows it better.' : 'With these numbers it hardly shows, because nothing was flat.');
  if (!S.p.stop) {
    const c3 = [0, 1, 2], most = (c) => 255 * (S.p.off.includes(C.LIGHT) ? 1 : S.p.light[c]), end = (c) => most(c) * (S.p.off.includes(C.TINT) ? 1 : S.p.tint[c]), cut = c3.filter((c) => end(c) > 255.5), saved = c3.filter((c) => most(c) > 255.5 && end(c) <= 255.5);
    return '**The detail is back.** The stop came too early: it cut every bright number to the same 255, and no later step could tell them apart. The program still stops at 255, but at the very end.' +
      (saved.length ? ` By then the tint has brought ${list(saved.map((c) => RGB[c]))} down, so ${saved.length > 1 ? 'their' : 'its'} shades survive.` + (cut.length ? ` Only the brightest ${list(cut.map((c) => RGB[c]))} is still cut.` : '') : '');
  }
  return !S.p.off.length ? POINT + ' a step to see which pixels it changes. When you know which one it is, take it out.' :
    still ? 'That changes the look, but the bright places are still flat. Restore it, and try another.' : lost ? 'The detail is back, but the look went with it. Restore it, and find the step that only cuts.' : 'That isn’t the one. Restore it, and try another.';
}
/** The photo around the ring, large, by day and as the program leaves it, with the number of shades in each. */
function closeUps() {
  const W = 120, H = 60, two = ['By day', 'At dusk'].map((name) => { const c = h('canvas', { width: W, height: H, 'aria-hidden': true }), n = h('span'); return { c, n, e: h('div', null, c, h('p.small', null, h('b', null, name), ': ', n)) }; });
  return [aside(h('div.close', { role: 'status' }, two.map((t) => t.e))), () => {
    const [x, y] = place(), X = clamp(x - W / 2, 0, photo.W - W), Y = clamp(y - H / 2, 0, photo.H - H);
    [photo.px, new Uint8ClampedArray(M.memory.buffer, C.BASE, 4 * size())].forEach((all, i) => {      // the day, and what the program has just left in its memory: reading them off a canvas would cost most of a frame
      const img = new ImageData(W, H); for (let r = 0; r < H; r++) { const o = 4 * ((Y + r) * photo.W + X); img.data.set(all.subarray(o, o + 4 * W), 4 * W * r); }
      two[i].c.getContext('2d').putImageData(img, 0, 0); two[i].n.textContent = many(new Set(new Uint32Array(img.data.buffer)).size, 'shade');
    });
  }];
}
/** Rows of [line, its words]; a row with one entry is a heading. */
const worded = (rows) => rows.flatMap(([a, b]) => (b === undefined ? [h('div.name', null, a)] : [h('div.code', null, a), h('div.head', null, b)]));
/** Does this browser have a real graphics chip to use? Some imitate one. */
const real = () => gpu && !gpu.soft;
const fold = (name, ...inside) => h('details.fold.more', null, h('summary', null, name), ...inside);

const CHAPTERS = [
  { nav: 'A number', title: 'Change a number', stage: 'split', make() {
    const box = h('input', { type: 'checkbox', on: { change: (ev) => set({ together: ev.target.checked }) } }), link = h('label.small.link', null, box, 'keep all three the same'); box.checked = S.together;
    const [bytes, lit] = hex(), here = aside(bytes);
    const left = () => 2 - S.p.off.length;                          // how many of the two steps are still in
    return page(
      live(() => `A very small program has turned ${photo.own ? 'your photo' : 'this day'} to dusk.` + (!S.p.stop ? '' : ' It is a first draft with a mistake in it' + (!photo.own ? ': the clouds came out as one flat colour.' : flat(C.DRAFT) ? ': the brightest places came out as one flat colour.' : '.') + ' In chapter 3 you find the mistake and repair it.')),
      p('First, take hold of the program. You judge by looking; no coding needed.'),
      live(() => 'It is a list of lines. ' + ['You took out both steps that make the look. Restore them in chapter 3, or press Start over.', 'You took out one of the two steps that make the look, and this is the other. ', 'These are the two steps that make the look. '][left()] + (left() ? POINT + ' a line to read what it does.' : '')),
      live(() => left() && 'Take hold of a number and drag it sideways.', 'try'),
      program({ open: (n) => n === C.LIGHT || n === C.TINT, link }),
      live(() => left() && together()), live(() => left() && 'The 1.0 at the end of each line is for opacity, and leaves it as it was.', 'small'),
      live(() => `${here ? 'Here' : 'Under the photo'} is the whole program as your browser gets it: **${now.bytes.length} bytes**. Each pair is one byte, written like the pairs in a hex colour.` + (left() ? ' Drag again and watch the underlined pairs change. You are not changing a setting of the program. You are changing the program.' : '')),
      [here, lit],
      p('**The words for it.** A line like `f32x4.mul` is an **instruction**: one small thing to do, here to multiply. A number kept inside the program is a **constant**. The bytes are **machine code** for browsers, a kind called **WebAssembly**. Your browser translates them once more, for the chip in your device.', 'word'));
  } },
  { nav: 'One pixel', title: 'Follow one pixel', stage: 'pick', make: () => page(
    p('A pixel is four numbers from 0 to 255: red, green, blue and opacity. The program changes them step by step.'),
    live(() => 'Move the ring in the photo. Try ' + (photo.own ? 'a bright place, then a dark one' : 'the bright cloud, then the dark trees') + '. Does a number pass 255, the most a pixel can hold? After which step?', 'try'),
    live(passes),
    p('The four bars are red, green, blue and opacity. The thin line in each is 255, and a number in orange is above it. ' + POINT + ' a line to read what it does.', 'small'),
    program({ open: PIXEL, walk: true }),
    p('These numbers are real. The program ran on this pixel, with extra lines that wrote them down after every step.'),
    p('The lines work like a pile of cards: each one takes what it needs from the top, and leaves its result there for the next.'),
    p('**The words for it.** Watching one thing go through a program, step by step, is a **trace**. Numbers that stand side by side and are worked on together are a **vector**. It isn’t what a drawing program means by that.', 'word')) },
  { nav: 'The mistake', title: 'Find the step that flattened the clouds', stage: 'hunt', make: () => page(
    live(() => (!photo.own ? 'By day the clouds have detail. In the first draft of dusk they are one flat colour.' : flat(C.DRAFT) ? 'By day the bright places in your photo have detail. In the first draft of dusk the brightest are one flat colour.' :
      'The first draft of dusk makes bright places flat. In your photo that hardly shows; the lake shows it better.') + ' One step of the program did that.'),
    live(verdict, 'try', 'held'),
    closeUps(),
    program({ open: PIXEL, walk: true, cut: true }),
    p('**The words for it.** Cutting off what doesn’t fit is **clipping**, a word you may know from lost highlights in a photo. No later step can bring the detail back, so cut as late as you can.', 'word')) },
  { nav: 'The loop', title: 'Now the whole photo', stage: 'turn', make() {
    const range = h('input', { type: 'range', min: 0, max: 1000, 'aria-label': 'How far the loop has got', on: { input: () => { S.play = false; set({ turn: range.value / 1000 }); } } });
    const play = btn('Run it slowly', () => { S.play = !S.play; if (S.play && S.turn >= 1) S.turn = 0; ask(); });
    return page(timing(),
      p('Everything so far was about one pixel. The last lines of the program go to the next pixel and start again, until the photo is done.'),
      p('Drag down the photo, or run it slowly, and watch the program pass.', 'try'),
      [h('div.tools', null, play, range), () => { if (document.activeElement !== range || S.play) range.value = S.turn * 1000; play.textContent = S.play ? 'Stop' : 'Run it slowly'; }],
      program({ open: (n) => n === 'next pixel' }),
      live(() => { const k = Math.floor(S.turn * size()), left = size() - k; return `At pixel ${count(k)} of ${count(size())}. ` + (left ? 'Is this the end? No: go round again.' : 'Is this the end? Yes: the program is done.'); }),
      p('A pixel is 4 bytes, so the program moves on by 4. Drag that 4 to 8 and look closely at the photo. Then try 5.', 'try'),
      live(() => (S.p.step === 4 ? '' : (S.p.step % 4 ? `${many(S.p.step, 'byte')} is not a whole number of pixels, so the program keeps landing in the middle of one, and treats ${S.p.step % 2 ? 'green' : 'blue'} as if it were red. It can’t tell. It does what the number says.` : `${S.p.step} bytes is ${S.p.step / 4} pixels, so only every ${S.p.step === 8 ? 'second' : S.p.step === 12 ? 'third' : S.p.step / 4 + 'th'} pixel is done.`) + ' In the other chapters it moves on by 4 again.')),
      h('h2', null, 'Does it keep up with a screen?'),
      p('One pixel takes almost no time. But many screens show 60 pictures a second, and that leaves 16.7 ms for each.'),
      bars(() => SIZES.map(([name]) => [name, cpuTime(name)])),
      live(() => { const t = cpuTime('4K'); return !t ? '' : `Timed on your processor (CPU)${S.p.step === 4 ? '' : ', with the loop moving on by 4'}. ` + (t > FRAME ? 'At 60 pictures a second a 4K video would stutter with this program: the next picture is due before the last pixel is done.' : `At 60 pictures a second this program would keep up with a 4K video, with ${ms(FRAME - t)} a picture left for everything else.`) + ' The next two chapters are about speed.'; }),
      p('**The words for it.** Lines that are run again and again are a **loop**. One time round is a **turn**, or an iteration.', 'word'));
  } },
  { nav: 'Four at once', title: 'Fast: four at once', stage: 'pick', remake: true, fixed: true, make() {
    const all = C.oneSteps(DATA, S.p), red = all.filter((s) => s.name.startsWith('red')), rest = all.filter((s) => /^(green|blue)/.test(s.name)), wide = now.steps.filter((s) => PIXEL(s.name)), n = (q) => q.reduce((a, s) => a + s.lines.length, 0);
    const one = C.assemble(all.flatMap((s) => s.lines)).bytes, four = now.bytes, key = ' ' + S.p.stop + S.p.off; let same = null;
    (async () => {
      await wait(60);
      const run = (b) => dusk(M.load(b)).slice(), a = run(one), b = run(four); same = a.reduce((k, x, i) => k + (x !== b[i]), 0); ask();
      await time('one' + key, one, size()); ask(); await time('four' + key, four, size()); ask();
    })();
    const block = (steps, pale) => steps.flatMap((s) => s.lines).map((l) => { const e = line('wasm', l); if (pale) e.className += ' pale'; return e; });
    return page(
      p('You have used a trick for speed since chapter 1. The numbers stand in fours, and one line of the program works on all four at the same time.'),
      p('Here is one pixel, done both ways. Drag the slider to let time pass.', 'try'),
      orders('beat', () => {
        const made = course(pixel()), names = moves().map(([x]) => x), k = names.length, rows = RGB.map((_, c) => made.map((v) => ({ text: Math.abs(v[c] - Math.round(v[c])) < 0.05 ? String(Math.round(v[c])) : v[c].toFixed(1) })));
        return { names, end: 3 * k, sides: [{ title: '**One at a time**', rows: rows.slice(0, 3), labels: RGB, when: (r, s) => r * k + s }, { title: '**Four at once**', rows, labels: RGB, when: (r, s) => s }] };
      }),
      live(() => { const k = moves().length, t = Math.min(S.beat, 3 * k), done = Math.floor(t / k); return t === 3 * k ? 'Now both are done. On the left, opacity never had a turn: nothing changes it.' : `After ${many(t, 'moment')}, four at once ${t >= k ? 'is done' : `has taken all four through ${many(t, 'step')}`}, and one at a time ${['is still busy with red', 'has finished red', 'has finished red and green'][done]}.`; }),
      live(() => (same === null ? '' : same ? `${count(same)} bytes of the two pictures differ.` : 'Both make the same picture, down to the last byte. The clock tells them apart:')),
      bars(() => [['one at a time', times.get('one' + key)], ['four at once', times.get('four' + key)]], false),
      live(() => { const a = times.get('one' + key), b = times.get('four' + key), r = a / b; return !a || !b ? '' : 'Timed on your machine, one after the other. ' + (r < 1.05 ? 'Here four at once is no faster.' : `Four at once is **${r.toFixed(1)} times** as fast.`) + (Math.abs(r - 4) < 0.05 ? '' : (r > 4 ? ' More than four?' : ' Why not four times?') + ' A processor overlaps its lines wherever it can, so they don’t add up like minutes. Only the clock knows.'); }),
      fold(`The lines of both: ${3 * n(red)} for a pixel’s colours, and ${n(wide)}`, readable(h('div.sideby', null, h('div.head', null, 'red, then lines like these for green and for blue'), h('div.head', null, 'all four together'), h('div.code', null, block(red), block(rest, true)), h('div.code', null, block(wide))))),
      p('**The words for it.** One instruction on many numbers is **SIMD**, short for single instruction, multiple data. It is more speed from the same chip.', 'word'));
  } },
  { nav: 'Thousands', title: 'Faster: thousands at once', stage: 'gpu', facts: () => '', make() {
    wakeGpu(); let diff = null, was = '', asleep = 0, shape = null, nums = [];
    const src = h('div.sideby.said.glsl');
    const code = () => {
      const is = JSON.stringify([S.p.stop, S.p.off]);
      if (is !== shape) {
        shape = is; nums = []; src.replaceChildren(...worded(C.frag(DATA, S.p).split('\n').filter((l) => /^ {2}\S/.test(l)).map((l) => {
          const lit = /\*= vec4/.test(l) && !S.p.off.includes(C.LIGHT) && !nums.length, k = lit ? light : /\*= vec4/.test(l) ? tint : null;
          if (!k) return [l.trim(), /min/.test(l) ? C.STOP.name : /texelFetch/.test(l) ? 'pick up my own pixel' : 'round'];
          const mine = [0, 1, 2].map(k); nums.push(...mine); return [h('span', null, 'px *= vec4(', mine.flatMap((n, i) => (i ? [', ', n] : [n])), ', 1.0);'), lit ? C.LIGHT : C.TINT];
        })));
      }
      nums.forEach((n) => n.show());
      if (gpu && now.key !== was && !S.held) { was = now.key; diff = null; clearTimeout(asleep); asleep = setTimeout(() => { gpu.draw(photo.W, photo.H); const a = gpu.read(photo.W, photo.H), b = dusk(now.run); let n = 0, far = 0; for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) { n++; far = Math.max(far, Math.abs(a[i] - b[i])); } diff = [n, far]; ask(); }, 120); }
    };
    const chip = ['which pixel am I: across', 'and down', 'pick up my pixel', 'wait for it', 'red × 1.28, which is 1.6 × 0.8', 'green × 0.784, which is 1.6 × 0.49', 'blue × 0.72, which is 1.6 × 0.45', 'put it in the new photo', 'done'];
    const cells = 12, REC = DATA.page, timed = () => (real() ? SIZES.map(([name, s]) => [name, cpuTime(name), gpuTime(s)]) : REC ? REC.rows : []);
    return page(timing(real()),
      p('A graphics chip (GPU) is built to do the same small job very many times over. Every pixel gets its own copy of these lines, and a great many copies run at the same time: nearly 25,000 on an M1, says Apple. So there is no loop to write.'),
      [src, code],
      p('The lines look different, because browsers take programs for the graphics chip in a language of their own. The steps are the ones you know. Only “put it back” is missing: the chip does that by itself.', 'small'),
      live(() => S.p.off.length < 2 && 'Drag a number.' + (real() ? ' The photo is now drawn by your graphics chip.' : ''), 'try'),
      live(() => (!gpu ? `This browser gives the page no graphics chip (${gpuWhy}), so the photo is still the processor’s.` : (gpu.soft ? 'This browser has no graphics chip to use, so the processor imitates one. ' : '') + (S.held ? 'Let go, and the page compares the two pictures.' : diff === null ? 'Comparing the two pictures…' : diff[1] > 1 ? 'The two pictures don’t match, and rounding can’t explain that. Either the browser has taken the graphics chip away from this page, and loading it again helps, or it doesn’t let pages read such pictures back.' : diff[0] ? `${count(diff[0])} of ${count(4 * size())} bytes differ from the processor’s picture, each by 1: near a half, two chips may round to different sides.` : `The picture is the same as the processor’s, all ${count(4 * size())} bytes.`))),
      h('h2', null, 'The same work, in another order'),
      p('Here are twelve pixels, each with the steps it goes through. Drag the slider to let time pass. This shows the order, not the speed.', 'try'),
      orders('tick', () => {
        const [, y] = place(), names = moves().map(([x]) => x), k = names.length, rows = Array.from({ length: cells }, (_, i) => { const o = 4 * (y * photo.W + Math.floor((i + 0.5) / cells * photo.W)); return course([...photo.px.subarray(o, o + 4)]).map((v) => ({ style: `background:rgb(${v.slice(0, 3).map((x) => Math.round(clamp(x, 0, 255))).join(' ')})` })); });
        return { names, end: cells * k, sides: [{ title: '**Processor**: one pixel, all its steps, then the next pixel', rows, when: (r, s) => r * k + s }, { title: '**Graphics chip**: the whole group, one step, then the next step', rows, when: (r, s) => s }] };
      }),
      live(() => { const n = moves().length, t = Math.min(S.tick, n * cells); return (t >= n * cells ? 'Now both are done.' : `After ${many(t, 'moment')}, the graphics chip ` + (t >= n ? 'is done' : `has taken all twelve through ${many(t, 'step')}`) + `, and the processor has finished ${many(Math.floor(t / n), 'pixel')}.`) + (S.p.off.includes(C.LIGHT) || S.p.stop ? '' : ' White under “light” is above 255, not lost yet.'); }, 'small'),
      p('A graphics chip works on many such groups at once. The price: a pixel can’t use its neighbour’s new colour, because it may not be ready yet.'),
      h('h2', null, 'Does it keep up?'),
      real() || !REC ? null : p(`There is no graphics chip here to time. This is how the page timed the two chips of an ${REC.chip} on ${on(REC.on)}:`),
      bars(() => timed().flatMap(([name, a, b]) => [[name + ', processor', a], [name + ', graphics chip', b]])),
      live(() => { const [, a, b] = timed()[2] || []; return !a || !b ? '' : `A 4K picture takes ${real() ? 'your' : 'that'} processor ${ms(a)}, on one of its cores, and ${real() ? 'your' : 'that'} graphics chip ${ms(b)}` + (a / b > 1.5 ? `: about ${Math.round(a / b)} times as fast.` : '.'); }),
      h('h2', null, 'What the chip gets'),
      p('A web page can’t give a graphics chip its machine code directly. A translator, called the driver, makes it from the lines above. For an Apple M1 it did what a designer might do: it merged light and tint into one step, 1.6 × 0.8 = 1.28, like flattening two layers.'),
      fold('The nine lines it wrote', h('div.sideby.said', null, worded(DATA.gpu.comp.map(([, s], i) => [s, chip[i]]))), p('Recorded from a version of the finished program that leaves the rounding to the chip and puts its pixel back itself.', 'small')),
      p('**The words for it.** A small program that every pixel runs is a **shader**. Sharing the work out like this is **running in parallel**.', 'word'));
  } },
  { nav: 'The table', title: 'A table instead of lines', stage: 'dots', facts: () => '640 bytes of settings, 524,288 bytes of table', make: neural },
  { nav: 'Take it', title: 'Take it with you', stage: 'split', fixed: true, make: leave },
  { nav: 'Extra: Arm', extra: true, title: 'Extra: the lines an Arm chip runs', stage: 'pick', fixed: true, facts: () => `${4 * C.armSteps(DATA, S.p).flatMap((s) => s.lines).filter((l) => !LABEL(l)).length} bytes of program, 4 for each line`, make() {
    const root = h('div.sideby.said'), range = h('input', { type: 'range', min: 0, 'aria-label': 'Which line has just run', on: { input: () => set({ line: +range.value }) } });
    const hand = values(), boxes = [['v0', 'the pixel; its first part is s0', hand], ['v1', 'the light'], ['v2', 'the tint'], ['x0', 'which pixel'], ['x1', 'pixels left'], ['x2', 'where the numbers are']].map(([k, what, e]) => ({ k, e: h('div.box.b' + k[0] + (e ? '.wide' : ''), null, h('span.what', null, h('b', null, k), ' ' + what), e || h('span.val')) }));
    const step = (by) => btn(by < 0 ? 'Back' : 'Next line', () => set({ line: clamp(S.line + by, 0, +range.max) }));
    const code1 = h('code'), said = h('b'), stepper = h('div', { role: 'status' }, h('div.tools', null, step(-1), step(1), range), h('div.now', null, code1, said), h('div.boxes', null, boxes.map((b) => b.e))); let made = '', code = [], at = -1;
    const UNSET = 'not set yet', START = { n: -1, line: '–', x: [0, 1, 0], v: [0, 1, 2].map(() => [0, 0, 0, 0]), wrote: null };      // before the first line: whoever calls the program has filled x0 and x1
    const val = (t, k) => (k === 'x0' ? (t.x[0] ? 'the next one' : 'the one in the ring') : k === 'x1' ? String(t.x[1]) : k === 'x2' ? (t.x[2] ? 'at L3' : UNSET) : t.v[+k[1]].some((x) => x) ? t.v[+k[1]].map((x) => (Math.abs(x - Math.round(x)) < 0.005 ? Math.round(x) : +x.toFixed(2))).join('  ') : UNSET);
    const show = () => {
      const all = C.armSteps(DATA, S.p), key = JSON.stringify([S.p.light, S.p.tint, S.p.off]);
      if (key !== made) {
        made = key; code = [];
        const row = (l) => { const e = h('span.l', null, l); if (!LABEL(l)) code.push(e); return [e, LABEL(l) ? (l === 'L3:' ? 'the place x2 points to' : 'a place to jump to') : C.JOB[l]]; };
        root.replaceChildren(...worded(all.flatMap((s) => (s.name === 'light' || s.name === 'tint' ? [...(s.name === 'light' ? [['the stored numbers']] : []), ...s.lines.filter(LABEL).map(row), [h('span.l', null, '.float ' + s.lines.filter((l) => !LABEL(l)).map((l) => l.slice(7)).join(', ')), 'the ' + s.name]] : [[s.name || 'set up'], ...s.lines.map(row)]))));
      }
      const runs = [START, ...C.arm(all, pixel(), 1)], i = Math.min(S.line, runs.length - 1), r = runs[i], q = runs[i - 1] || r; range.max = runs.length - 1; range.value = i;
      code.forEach((e, k) => e.classList.toggle('on', r.n === k));
      if (at !== i) { if (at >= 0 && r.n >= 0 && WIDE.matches) code[r.n].scrollIntoView({ block: 'nearest' }); at = i; }      // the line that ran stays in sight; the buttons beside it don’t move
      for (const b of boxes) { const a = val(r, b.k); b.e.classList.toggle('new', a !== val(q, b.k)); if (b.k !== 'v0') b.e.lastChild.textContent = a; else { hand.style.visibility = a === UNSET ? 'hidden' : 'visible'; hand.show(r.v[0], q.v[0]); } }
      code1.textContent = r.line; said.textContent = i ? C.JOB[r.line] + (r.wrote && !q.wrote ? '. The new pixel is in the photo.' : '') : 'Nothing has run yet. x0 and x1 are filled in beforehand: which pixel, and how many.';
    };
    return page(
      p('What you changed was machine code for browsers. An Arm chip, the kind in phones and newer Macs, can run these lines directly, with no translator in between. A web page can’t do that, so this page imitates the chip, one line at a time.'),
      p(`Press **Next line**${WIDE.matches ? ' under the photo' : ''} and watch the boxes. They hold what the lines work on. The light and the tint are in theirs already, and next the program picks up the pixel in the ring.`, 'try'),
      live(() => (S.p.stop ? 'Your program still has the early stop from chapter 3. These lines don’t, so a bright pixel may end differently here than in the ring.' : '')),
      live(() => (S.p.off.length ? `${S.p.off.length > 1 ? 'The steps you took out are' : 'The step you took out is'} still here, multiplying by 1, which changes nothing.` : '')),
      aside(stepper), [null, show],
      root,
      p('The steps are the ones you know, in the same order. New are the boxes: almost every line names the ones it works with.'),
      p('On two Apple chips, an M1 and an M4, the finished program gave the right number for every value a pixel can hold.', 'small'),
      p('**The words for it.** The boxes are **registers**. A chip has only a few dozen of them, and nothing is quicker to reach.', 'word'));
  } },
];

// ---------------------------------------------------------------------------------------------------- the neural chip
const WORKED = `The new picture is worked out in this page, from the same table and by the same rule. An M1’s neural chip ran the four looks and ${DATA.npu.random.tables + 1} painted tables, and never strayed from the rule by more than two thousandths of full brightness.`;
const NAMES = { keep: 'Keep', mirror: 'Mirror', blur: 'Blur', smear: 'Smear', painted: 'Your own' };
const unb64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
const LOOK = () => (S.look === 'painted' ? C.painted(S.cells) : C.LOOKS[S.look]);
const theTable = () => once('table' + S.look + (S.look === 'painted' ? S.cells : ''), () => C.table(LOOK()));
const theDots = () => once('dots' + photo.H + photo.own, () => C.dots(photo.px, photo.W, photo.H));
/** What the chip answered, when this very case was recorded, or null. */
const recorded = () => { const r = !photo.own && DATA.npu.runs.find((q) => q.look === S.look && q.strength === S.strength && q.look !== 'painted'); return r ? { ...r, out: unb64(r.out) } : null; };
function newDots() {
  const r = recorded(); if (r) return r.out;
  const old = theDots(), w = theTable(), out = new Uint8Array(3 * C.DOTS);
  for (let c = 0; c < 3; c++) C.through(w, Array.from({ length: C.DOTS }, (_, i) => C.unhalf(C.half(old[3 * i + c] / 255))), S.strength).forEach((v, i) => { out[3 * i + c] = Math.round(clamp(v, 0, 1) * 255); });
  return out;
}
function neural() {
  const grid = h('div.paint', { role: 'group', 'aria-label': 'How much a new pixel takes from the old pixels around it. Arrow keys move, Enter paints.' }), tab = h('canvas', { width: 512, height: 512, role: 'img', 'aria-label': 'The whole table: 512 rows, one for each new pixel' });
  const N = C.SIDE, MID = (N * N - 1) / 2; let painting = false, drawn = '';
  const paint = (i) => { const cells = S.look === 'painted' ? [...S.cells] : C.cells(C.LOOKS[S.look] || C.LOOKS.keep); cells[i] = S.brush; set({ look: 'painted', cells }); };
  const cell = Array.from({ length: N * N }, (_, i) => h('button', { type: 'button', on: { pointerdown: (ev) => { ev.preventDefault(); keep(); painting = true; ev.target.releasePointerCapture?.(ev.pointerId); paint(i); }, click: (ev) => { if (!ev.detail) { keep(); paint(i); } }, focus: () => { cell.forEach((e, k) => { e.tabIndex = k === i ? 0 : -1; }); } } })); grid.append(...cell); cell.forEach((e, i) => { e.tabIndex = i === MID ? 0 : -1; });
  grid.addEventListener('keydown', (ev) => { const by = ARROWS[ev.key], i = cell.indexOf(ev.target); if (!by || i < 0) return; ev.preventDefault(); cell[N * clamp((i / N | 0) + by[1], 0, N - 1) + clamp(i % N + by[0], 0, N - 1)].focus(); });
  grid.addEventListener('pointermove', (ev) => { painting &&= ev.buttons > 0; if (!painting) return; const at = document.elementFromPoint(ev.clientX, ev.clientY), i = cell.indexOf(at); if (i >= 0 && (S.look !== 'painted' || S.cells[i] !== S.brush)) paint(i); });
  const looks = h('div.tools', { role: 'group', 'aria-label': 'Look' }, Object.keys(NAMES).map((k) => btn(NAMES[k], () => { keep(); set({ look: k }); }, { 'data-k': k })));
  const brushes = h('div.tools', { role: 'group', 'aria-label': 'Paint with' }, h('span.small', null, 'amount'), [1, 0.5, 0, -0.5].map((v) => btn(v < 0 ? '−½' : v === 0.5 ? '½' : String(v), () => set({ brush: v }), { 'data-b': v })));
  const much = number({ name: 'brightness', min: 0, max: 2, step: 0.01, px: 3, home: 1, get: () => S.strength, put: (v) => set({ strength: v }) });
  const show = () => {
    for (const b of looks.children) b.setAttribute('aria-pressed', b.dataset.k === S.look);
    for (const b of brushes.querySelectorAll('button')) b.setAttribute('aria-pressed', +b.dataset.b === S.brush);
    much.show(); const f = LOOK();
    cell.forEach((e, i) => { const dx = i % N - C.REACH, dy = (i / N | 0) - C.REACH, v = f ? f(dx, dy) : 0; e.textContent = v ? String(+v.toFixed(2)).replace(/^(-?)0\./, '$1.') : ''; e.className = (i === MID ? 'mid ' : '') + (v < 0 ? 'neg' : v > 0.6 ? 'dark' : v > 0.4 ? 'half' : ''); if (v > 0) e.dataset.v = ''; else delete e.dataset.v; e.style.setProperty('--p', clamp(v, 0, 1)); e.setAttribute('aria-label', `${dx} across, ${dy} down: ${+v.toFixed(2)}`); });
    const w = theTable(), key = S.look + S.cells; const x = tab.getContext('2d');
    if (key !== drawn) {
      drawn = key; let top = 0; for (const v of w) top = Math.max(top, Math.abs(v));
      const img = tab.img = x.createImageData(512, 512), d = img.data;
      for (let i = 0; i < w.length; i++) if (w[i]) { const a = Math.sqrt(Math.abs(w[i]) / top), k = 4 * i; if (w[i] < 0) { d[k] = 255; d[k + 1] = 90; d[k + 2] = 50; d[k + 3] = 60 + 195 * a; } else { d[k] = 128; d[k + 1] = 110; d[k + 2] = 160; d[k + 3] = 70 + 185 * a; } }
    }
    x.putImageData(tab.img, 0, 0); x.fillStyle = '#ff7a45'; x.fillRect(0, S.dot - 1, 512, 3);
  };
  const sum = () => S.cells.reduce((a, x) => a + x, 0), about = live(() => (S.look === 'mirror' ? 'No squares for this one: a pixel takes only from the one across the photo.' : 'What a new pixel takes from the old ones around it. The middle square is the pixel itself.' +
    (S.look !== 'painted' ? '' : S.cells.every((x) => !x) ? ' All of yours are 0, so nothing is left: the picture is black.' : sum() <= -0.25 ? ' Yours add up to less than 0. They take away more light than they add, so most of the picture is black.' : sum() < 0.25 ? ' Yours add up to about 0, so mostly edges are left.' : ' The page scales yours to add up to 1, so the picture stays about as bright.')), 'small');
  return page(
    p('Most newer phones and many laptops have a third kind of processor: the neural chip (NPU), built for running AI models. (Often all three sit side by side on one piece of silicon.) For dusk, each new pixel needs one old pixel. This chip is built to mix many old pixels into each new one, so here it gets a job like blur.'),
    p('It starts from the day photo again, the middle of it made small: 32 × 16 pixels. A new pixel can take something from each of the 512 old ones, and a table says how much.'),
    [looks, show],
    p('Choose a look, then ' + POINT.toLowerCase() + ' a pixel in the new picture. The old picture shows which pixels it takes from.', 'try'),
    h('div.pair', null, h('div', null, about[0], grid,
      h('p.small.paints', null, h('b', null, 'Paint your own:'), ' choose an amount, then press the squares. Below 0 takes light away.'), brushes, h('p.small', null, 'brightness of the whole picture ', much)),
      h('div', null, tab, p('The whole table: one row for each new pixel, 512 numbers in each. The orange row belongs to the pixel you chose. The stronger a dot, the bigger its number.', 'small'))), [null, about[1]],
    live(() => { const r = recorded(); return r ? `The new picture is what an M1’s neural chip answered, recorded on ${on(DATA.npu.on)}: a table of ${count(C.DOTS * C.DOTS)} numbers for each colour, in **${ms(r.ms)}**. The processor of the same M1 took ${ms(DATA.npu.cpu.ms)} with a plain program.` : WORKED; }),
    p('A graphics chip could do this too. A neural chip does nothing else, and is made to do it on little battery. It pays off when there are thousands of tables, much bigger than this one.'),
    p('That is what an AI model is: mostly tables like this. But nobody paints them. A computer changes the numbers a little, again and again, until the results match the examples. That is called **training**.'),
    p('There are no lines left to read. Every look runs with the same 640 bytes of settings, and only the brightness is written into them. What the program does is all in the table.'),
    p('**The words for it.** The numbers in the table are **weights**. Going through the table row by row is a **matrix multiplication**, and that is what neural chips are built around.', 'word'));
}

// ---------------------------------------------------------------------------------------------------- the last chapter
/** The photo as this program leaves it, as a file: your own in its own size, up to the 16 million pixels every browser can draw. */
async function picture() {
  const from = photo.full || dayCanvas, k = Math.min(1, Math.sqrt(2 ** 24 / (from.width * from.height))), W = Math.floor(from.width * k), H = Math.floor(from.height * k), c = h('canvas', { width: W, height: H }), x = c.getContext('2d');
  x.fillStyle = '#fff'; x.fillRect(0, 0, W, H); x.drawImage(from, 0, 0, W, H); const img = x.getImageData(0, 0, W, H);
  M.room(W * H + 16); M.bytes.set(img.data, C.BASE); now.run(C.BASE, C.BASE + 4 * W * H); img.data.set(new Uint8ClampedArray(M.memory.buffer, C.BASE, 4 * W * H)); x.putImageData(img, 0, 0);
  const type = photo.own && photo.type !== 'image/png' ? 'image/jpeg' : 'image/png';
  save((photo.own ? 'my-' : '') + 'dusk.' + type.slice(6).replace('jpeg', 'jpg'), await new Promise((done) => c.toBlob(done, type, 0.95)), type);
}
function leave() {
  const wasm = () => now.bytes, name = () => (now.published ? 'dusk' : 'my-dusk'), take = (b, what) => h('div.thing', null, b, h('span.small', null, rich(what)));
  const whole = h('section', { id: 'whole' }), mc = h('ilk-mc', { isa: 'wasm', cell: 'dusk' });
  mc.textContent = ''; for (const s of C.steps(DATA.wasm)) { if (s.name) mc.append(h('ilk-note', null, s.name)); mc.append((s.name ? '\n' : '') + s.lines.join('\n') + '\n'); }
  whole.append(h('details', null, h('summary', null, h('h2', null, 'The whole program, line by line, with its story')),
    p('This is the finished program. ILK, the project this page comes from, keeps programs as text like this, one line for each instruction, and makes the bytes straight from the lines.'),
    p('A language model read the lines and told their story: what they do, and for whom. ' + POINT + ' a part of the story to see its lines, or a line to see its part. The story explains the program; it doesn’t test it.'), mc));
  $('main').after(whole); if (mc.lines) mc.showStory(DATA.maps.wasm); else document.addEventListener('DOMContentLoaded', () => mc.showStory(DATA.maps.wasm), { once: true });
  return page(
    live(() => (now.published ? 'You have the finished program: 1.6 for the light; 0.8, 0.49 and 0.45 for the tint.' : same(S.p, fresh()) ? 'This is still the first draft, with the early stop that flattens the clouds. Chapter 3 is where you take it out.' :
      'This is your version. The page has tried it on every value a pixel can hold, and ' + (now.check[1] ? 'some come out wrong, so don’t take it with you yet.' : 'it does what its lines say.')) + ' Take what you need.'),
    h('div.take', null, h('h2', null, 'The picture'), take(btn('Save the picture', picture), 'What the program makes of the photo, in full size. To use another one, press “Use your own photo” first.')),
    h('div.take', null, h('h2', null, 'A picture now and then: the processor'), p('It starts at once, needs nothing set up, and works in all big browsers since 2023.'),
      take(copier('Copy for a web page', () => C.snippet(wasm())), 'A few lines of JavaScript with the program inside, for whoever builds your site.'),
      take(btn('Save the program', () => save(name() + '.wasm', wasm(), 'application/wasm')), 'Only the bytes, as a file for a developer.'),
      take(btn('Save the lines', () => save(name() + '.ilk.wasm.htm', C.listing(now.steps), 'text/html')), 'The same program as text, to read and to change.')),
    h('div.take', null, h('h2', null, 'Every frame of a video: the graphics chip'), p((DATA.page ? `An ${DATA.page.chip} draws a 4K frame in ${ms(DATA.page.rows[2][2])}, and its` : 'A 4K frame is little work for it, and your') + ' processor stays free for the rest.'),
      take(copier('Copy the shader', () => C.frag(DATA, S.p)), 'The lines from chapter 6, for a tool or a site that draws with WebGL 2.'),
      take(btn('Save the shader', () => save(name() + '.frag', C.frag(DATA, S.p), 'text/plain')), 'The same, as a file.')),
    h('div.take', null, h('h2', null, 'A look you have examples of, but no rule for: the neural chip'), p('When you have plenty of before and after but can’t write down the rule, a computer can find the numbers of the table for you. For that you need someone who trains models. The tables then run on the neural chip.'),
      take(btn('Save the table program', () => save(`look-${NAMES[S.look].toLowerCase().replace(' ', '-')}.anec`, C.anec(DATA.form, theTable(), S.strength), 'application/octet-stream')), `For engineers only: “${NAMES[S.look]}” from chapter 7. It runs on an M1 under Linux and not on macOS, where Apple’s Core ML makes such files.`)),
    p(`What was tried on real chips is the finished program, written for each of them: ${CHIPS}. Every value a pixel can hold, none wrong.`, 'small'),
    live(() => (now.published ? '' : 'Yours is a different one, so try it before you rely on it.'), 'small'),
    p('That was machine code: small steps in a row, and numbers you can take hold of. The next chapter is an extra, for when you want to see a real chip’s own lines.'));
}
/** The chips that ran the finished program, from the records: `ilk check` for the cells, ref/m1.py for the page's shader. */
const CHIPS = list([...new Set([...DATA.cells.filter(([c]) => c.startsWith('dusk/')).map(([c, at]) => ({ 'darwin-arm64': 'an Apple M4', 'linux-aarch64': 'an Apple M1', 'linux-x86_64': c.endsWith('vulkan') ? 'an NVIDIA GTX 1080' : 'an Intel PC' })[at])])]);

// ---------------------------------------------------------------------------------------------------- the photo
const pic = $('#pic'), view = $('#view'), mask = $('#mask'), ring = $('#ring'), split = $('#split'), cap = $('#cap'), dots = h('div', { id: 'dots', hidden: true });
$('figure').prepend(dots);
const dayCanvas = document.createElement('canvas');
function newPhoto() {
  for (const c of [view, mask, dayCanvas]) { c.width = photo.W; c.height = photo.H; }
  dayCanvas.getContext('2d').putImageData(new ImageData(photo.px, photo.W, photo.H), 0, 0);
  pic.style.setProperty('--ratio', photo.W / photo.H); pic.style.aspectRatio = photo.W + '/' + photo.H;
  if (gpu) gpu.photo(photo.px, photo.W, photo.H);
  cache.clear(); times.clear(); stale = true;
}
const MODES = { split: 'move split', pick: 'move pick', hunt: 'move pick', turn: 'move turn', gpu: '', dots: '' };
/** Draw the photo as the chapter wants it. */
function stage() {
  const mode = CHAPTERS[S.ch - 1].stage, x = view.getContext('2d'), n = size(), end = mode === 'turn' ? Math.floor(S.turn * n) : n;
  pic.className = MODES[mode]; pic.hidden = mode === 'dots'; dots.hidden = mode !== 'dots';
  split.hidden = mode !== 'split'; ring.hidden = mode !== 'pick' && mode !== 'hunt'; mask.hidden = !(mode === 'hunt' && S.show && !S.held);      // while a number is held, the photo shows what it does
  if (mode === 'dots') return drawDots();
  x.putImageData(new ImageData(dusk(now.run, end), photo.W, photo.H), 0, 0);
  $('#gpu').hidden = !(mode === 'gpu' && gpu);
  if (mode === 'gpu' && gpu) gpu.draw(photo.W, photo.H, S.held);
  if (mode === 'split') {
    const w = Math.round(S.split * photo.W); if (w) x.drawImage(dayCanvas, 0, 0, w, photo.H, 0, 0, w, photo.H);
    split.style.left = 100 * S.split + '%'; split.setAttribute('aria-valuenow', Math.round(100 * S.split));
  }
  if (!ring.hidden) {
    const px = pixel(), out = px.map((v, i) => C.says(S.p, v, i)); ring.style.left = 100 * S.at[0] + '%'; ring.style.top = 100 * S.at[1] + '%';
    ring.style.background = `linear-gradient(90deg,rgb(${px.slice(0, 3)}) 50%,rgb(${out.slice(0, 3)}) 50%)`; ring.setAttribute('aria-valuetext', `red ${px[0]}, green ${px[1]}, blue ${px[2]}; at dusk ${out.slice(0, 3)}`);
  }
  let hit = null; if (!mask.hidden) { hit = without(S.show); mask.getContext('2d').putImageData(hit.img, 0, 0); x.putImageData(new ImageData(dusk(now.run), photo.W, photo.H), 0, 0); }
  cap.textContent = { split: 'Drag the line to compare day and dusk.', pick: 'The ring holds the pixel by day (left half) and at dusk (right half). Drag it, or press where you want it.',
    hunt: hit ? `Bright: the ${count(hit.n)} of ${count(n)} pixels that would look different without “${S.show}”.` : 'The numbers are for the pixel in the ring. Drag it, or press where you want it. Below: what is around it, enlarged.',
    turn: 'Drag down the photo: the loop goes left to right, top to bottom, like reading.', gpu: !gpu ? '' : gpu.soft ? 'Drawn by the processor, which imitates a graphics chip here.' : `Drawn by your graphics chip${/\d/.test(gpu.name) ? ': ' : ', which this browser calls '}${C.chipName(gpu.name)}.` }[mode];      // a name without a number in it (Brave, Apple GPU) is the browser's, not the chip's
}
const small = { old: h('canvas', { width: 32, height: 16 }), new: h('canvas', { width: 32, height: 16 }), ear: h('canvas', { width: 640, height: 320 }), mark: h('canvas', { width: 640, height: 320 }) };
dots.append(h('div', null, h('p', null, h('b', null, 'Old picture.'), ' Outlined: what the new pixel takes from.'), h('div.on', null, small.old, small.ear)), h('div', null, h('p', null, h('b', null, 'New picture.'), ' ' + POINT + ' a pixel.'), h('div.on', { id: 'newdots', tabindex: 0, role: 'slider', 'aria-label': 'The chosen pixel of the new picture. Arrow keys move it.' }, small.new, small.mark)));
function drawDots() {
  const put = (c, b) => { const img = new ImageData(32, 16); for (let i = 0; i < C.DOTS; i++) img.data.set([b[3 * i], b[3 * i + 1], b[3 * i + 2], 255], 4 * i); c.getContext('2d').putImageData(img, 0, 0); };
  put(small.old, theDots()); put(small.new, newDots());
  const w = theTable().subarray(S.dot * C.DOTS, (S.dot + 1) * C.DOTS), top = Math.max(...w.map(Math.abs), 1e-9), e = small.ear.getContext('2d'), k = small.mark.getContext('2d');
  e.clearRect(0, 0, 640, 320); k.clearRect(0, 0, 640, 320);
  w.forEach((v, j) => { const a = Math.abs(v) / top; if (a < 0.005) return; const x = 20 * (j % 32), y = 20 * (j / 32 | 0); e.lineWidth = 1 + 3 * a; e.strokeStyle = v < 0 ? `rgb(255 80 40/${0.35 + 0.65 * a})` : `rgb(255 255 255/${0.3 + 0.7 * a})`; e.strokeRect(x + 2, y + 2, 16, 16); });
  for (const [s, l] of [['#000a', 6], ['#fff', 3]]) { k.lineWidth = l; k.strokeStyle = s; k.strokeRect(20 * (S.dot % 32) + 1, 20 * (S.dot / 32 | 0) + 1, 18, 18); }
  cap.textContent = `${C.ACROSS} × ${C.DOWN} pixels: the middle of the photo, made small enough for one table.`; $('#newdots').setAttribute('aria-valuetext', `pixel ${S.dot % 32 + 1} of 32 across, ${(S.dot / 32 | 0) + 1} of 16 down`);
}
{ // one hand on the photo
  const at = (ev, e) => { const r = e.getBoundingClientRect(); return [clamp((ev.clientX - r.left) / r.width, 0, 1), clamp((ev.clientY - r.top) / r.height, 0, 1)]; };
  let held = false;
  const move = (ev) => { const [x, y] = at(ev, pic), mode = CHAPTERS[S.ch - 1].stage; if (mode === 'split') set({ split: x }); else if (mode === 'pick' || mode === 'hunt') set({ at: [x, y] }); else if (mode === 'turn') { S.play = false; set({ turn: clamp((Math.floor(y * photo.H) + x) / photo.H, 0, 1) }); } };
  pic.addEventListener('pointerdown', (ev) => { if (ev.button || !pic.classList.contains('move')) return; ev.preventDefault(); held = true; pic.setPointerCapture(ev.pointerId); (split.hidden ? ring : split).focus({ preventScroll: true }); move(ev); });
  pic.addEventListener('pointermove', (ev) => { if (held) move(ev); });
  for (const t of ['pointerup', 'pointercancel', 'lostpointercapture']) pic.addEventListener(t, () => { held = false; });
  split.addEventListener('keydown', (ev) => { const by = { ArrowLeft: -0.02, ArrowRight: 0.02, Home: -1, End: 1 }[ev.key]; if (by) { ev.preventDefault(); set({ split: clamp(S.split + by, 0, 1) }); } });
  ring.addEventListener('keydown', (ev) => { const by = ARROWS[ev.key]; if (by) { ev.preventDefault(); const k = ev.shiftKey ? 1 : 12; set({ at: [clamp(S.at[0] + by[0] * k / photo.W, 0, 0.999), clamp(S.at[1] + by[1] * k / photo.H, 0, 0.999)] }); } });
  const nd = $('#newdots'); let on = false; const pick = (ev) => { const [x, y] = at(ev, nd); set({ dot: Math.min(15, Math.floor(y * 16)) * 32 + Math.min(31, Math.floor(x * 32)) }); };
  nd.addEventListener('pointerdown', (ev) => { ev.preventDefault(); on = true; nd.setPointerCapture(ev.pointerId); pick(ev); }); nd.addEventListener('pointermove', (ev) => { if (on || ev.pointerType === 'mouse') pick(ev); });
  for (const t of ['pointerup', 'pointercancel']) nd.addEventListener(t, () => { on = false; });
  nd.addEventListener('keydown', (ev) => { const by = ARROWS[ev.key]; if (by) { ev.preventDefault(); set({ dot: 32 * clamp((S.dot / 32 | 0) + by[1], 0, 15) + clamp(S.dot % 32 + by[0], 0, 31) }); } });
}

// ---------------------------------------------------------------------------------------------------- under the photo
const file = h('input', { type: 'file', accept: 'image/*', hidden: true, on: { change: () => { if (file.files[0]) own(file.files[0]); file.value = ''; } } });
const facts = { size: h('span'), time: h('span'), check: h('span'), pub: h('span.small', { style: 'flex-basis:100%' }) }, bUndo = btn('Undo', undo), bOver = btn('Start over', () => { keep(); back(START[kind()]); }), bLake = btn('Back to the lake', () => use(LAKE));
$('#facts').before(h('div', { id: 'aside' }));
$('#facts').append(facts.size, facts.time, facts.check, facts.pub, h('div.do', null, bUndo, bOver, btn('Use your own photo', () => file.click()), bLake, h('span.small', null, 'The lake is drawn by this page. Your own photo stays on your device.'), file));
function tell() {
  const c = CHAPTERS[S.ch - 1], ok = now.check && !now.check[1];
  bUndo.disabled = !past[kind()].some((s) => here(s) !== as()); bOver.disabled = as() === START[kind()]; bUndo.hidden = bOver.hidden = !!c.fixed; bLake.hidden = !photo.own;
  facts.pub.textContent = c.stage === 'dots' ? '' : c.extra ? `With ${same([S.p.light, S.p.tint, S.p.off], [C.PUBLISHED.light, C.PUBLISHED.tint, []]) ? 'the numbers of the finished program' : 'your numbers'}.` : now.published ? (c.facts ? 'With the numbers of the finished program.' : 'This is our finished program, byte for byte.') : !same(S.p, fresh()) ? 'This is your version.' + (c.fixed ? '' : ' Start over brings the first draft back.') :
    (ok && !c.facts ? 'But the lines themselves have a mistake in them.' : 'This is the first draft, with a mistake in it.') + (S.ch < 3 ? ' You find it in chapter 3.' : '');
  if (c.facts) { facts.size.textContent = c.facts(); facts.time.textContent = facts.check.textContent = facts.check.className = ''; return; }      // a chapter about another chip
  facts.size.textContent = many(now.bytes.length, 'byte') + ' of program'; facts.time.textContent = (now.took < 0.9 * TICK ? 'less than ' + ms(TICK) : TICK > 0.5 ? Math.round(now.took) + ' ms' : ms(now.took)) + ' for ' + (c.stage === 'turn' ? many(now.turns, 'turn') + ' of the loop' : many(size(), 'pixel'));
  facts.check.className = now.check ? (ok ? 'checked' : 'off') : ''; facts.check.textContent = !now.check ? '' : ok ? 'does what its lines say, for every value a pixel can hold' : `${count(now.check[1])} of 1,024 values come out wrong`;
  facts.check.title = 'After every change the page runs the program on all 256 values of all four channels, and compares with plain arithmetic.';
}
/** Put another photo in, and make the chapter again: its times and comparisons were about the old one. */
const use = (q) => { photo = q; newPhoto(); shown = 0; ask(); };
/** Someone's own photo, on this page only: 960 wide, and cut to a shape between 2:1 and 4:5. The whole of it stays at hand for chapter 8. */
async function own(blob) {
  let img; try { img = await createImageBitmap(blob); } catch { cap.textContent = 'This page can’t use that file. Try a JPEG or a PNG.'; return; }
  const H = 2 * Math.round(clamp(960 * img.height / img.width, 480, 1200) / 2), k = Math.max(960 / img.width, H / img.height), c = document.createElement('canvas'); c.width = 960; c.height = H;
  const x = c.getContext('2d', { willReadFrequently: true }); x.imageSmoothingQuality = 'high'; x.fillStyle = '#fff'; x.fillRect(0, 0, 960, H); x.drawImage(img, (960 - k * img.width) / 2, (H - k * img.height) / 2, k * img.width, k * img.height);
  use({ W: 960, H, px: x.getImageData(0, 0, 960, H).data, own: true, full: img, type: blob.type });
}
document.addEventListener('dragover', (ev) => ev.preventDefault());
document.addEventListener('drop', (ev) => { ev.preventDefault(); const all = [...ev.dataTransfer.files], f = all.find((q) => q.type.startsWith('image/')) || all[0]; if (f) own(f); });

// ---------------------------------------------------------------------------------------------------- a line, in words
const tip = $('#tip');
function say(e, x, y) {
  const words = e && e.dataset.isa && (e.dataset.words || C.MC.say(e.dataset.isa, e.textContent.trim().replace(/\s+/g, ' '), BOXES));      // the line as it stands now: its numbers may have moved
  tip.hidden = !words; if (!words) return;
  tip.textContent = /^[a-z]+\d/.test(words) ? words : words[0].toUpperCase() + words.slice(1); const w = tip.offsetWidth, t = tip.offsetHeight;
  tip.style.left = clamp(x + 12, 8, innerWidth - w - 8) + 'px'; tip.style.top = (y + 20 + t > innerHeight ? y - t - 12 : y + 20) + 'px';
}
document.addEventListener('pointermove', (ev) => { if (ev.pointerType === 'mouse') say(ev.target.closest && !ev.target.closest('.grip') ? ev.target.closest('.l') : null, ev.clientX, ev.clientY); });
document.addEventListener('click', (ev) => say(ev.target.closest('.grip') ? null : ev.target.closest('.l'), ev.clientX, ev.clientY));
addEventListener('scroll', () => { const e = $('.l.read'); if (e) beside(e); else tip.hidden = true; }, { passive: true });
const beside = (e) => { const r = e.getBoundingClientRect(); say(e, r.left, r.bottom - 14); };
/** Lines the keyboard can read: one stop for Tab, then up and down go from line to line, and each says what it does. */
function readable(root) {
  root.tabIndex = 0; root.setAttribute('role', 'group'); root.setAttribute('aria-label', 'The lines. Up and down go through them and say what each one does.');
  let i = -1; const off = () => { const e = $('.l.read', root); if (e) e.classList.remove('read'); tip.hidden = true; };
  root.addEventListener('keydown', (ev) => {
    const by = ARROWS[ev.key]; if (!by || !by[1] || ev.target !== root) return;
    ev.preventDefault(); off(); const all = [...root.querySelectorAll('.l[data-isa]')].filter((e) => e.checkVisibility()), e = all[i = clamp(i + by[1], 0, all.length - 1)];
    e.classList.add('read'); e.scrollIntoView({ block: 'nearest' }); beside(e);
  });
  root.addEventListener('blur', off);
  return root;
}

// ---------------------------------------------------------------------------------------------------- where we are
let shown = 0, was = 0, from = '', show = () => {};                // the chapter on the page (0: make it again), the one before it, and the program it was made from
WIDE.addEventListener('change', () => { shown = 0; ask(); });
$('#nav').append(...CHAPTERS.map((c, i) => h('a', { href: '#' + (i + 1) }, h('b', null, c.extra ? '+' : i + 1), c.nav)));
function open() {
  const c = CHAPTERS[S.ch - 1], root = $('#lesson'), next = CHAPTERS[S.ch], back = CHAPTERS[S.ch - 2]; shown = S.ch; S.show = S.hot = null; S.play = false; tip.hidden = true;
  if ($('#whole')) $('#whole').remove(); $('#aside').textContent = '';
  const [nodes, f] = c.make(); show = f;
  root.replaceChildren(h('h1', { tabindex: -1 }, c.title), ...nodes, h('div.next', null, back ? h('a.back', { href: '#' + (S.ch - 1) }, '← ' + back.nav) : h('span'), next ? h('a.btn.go', { href: '#' + (S.ch + 1) }, next.title + ' →') : h('span')));
  [...$('#nav').children].forEach((a, i) => { if (i + 1 !== S.ch) return a.removeAttribute('aria-current'); a.setAttribute('aria-current', 'step'); const n = a.parentNode; n.scrollLeft += a.getBoundingClientRect().left - n.getBoundingClientRect().left - (n.clientWidth - a.offsetWidth) / 2; });      // the bar only: scrollIntoView could move the page
  document.title = c.title + ' · dusk'; from = now.key; if (was !== S.ch) scrollTo(0, 0); was = S.ch;      // made again, a chapter stays where it was
}
/** The address keeps the chapter and the program, so a link shows someone else what you see. */
const address = () => { const d = C.DRAFT, q = S.p, s = [S.ch, ...(same(q.light, d.light) ? [] : ['light=' + q.light]), ...(same(q.tint, d.tint) ? [] : ['tint=' + q.tint]), ...(q.stop ? [] : ['stop=out']), ...(q.off.length ? ['out=' + q.off.map((x) => (x === C.LIGHT ? 'light' : 'tint'))] : []), ...(q.step === 4 ? [] : ['step=' + q.step])]; return '#' + s.join('&'); };
let wrote = null, later = 0;                                      // the address as this page last wrote or read it: anything else there is a link, Back, or typing
function read() {
  let link = location.hash.slice(1); try { link = decodeURIComponent(link); } catch { /* a stray % is no reason to show nothing */ }
  const first = wrote === null, [ch, ...rest] = link.split('&'), q = Object.fromEntries(rest.map((x) => x.split('=')));
  S.ch = clamp(parseInt(ch, 10) || 1, 1, CHAPTERS.length); wrote = location.hash;
  if (rest.length && (first || !(history.state && history.state.own))) {      // Back changes the chapter and leaves the program as it is
    const three = (s, d, top) => { const v = (s || '').split(',').map(Number); return v.length === 3 && v.every(Number.isFinite) ? v.map((x) => clamp(+x.toFixed(3), 0, top)) : [...d]; }, d = C.DRAFT;
    S.p = { light: three(q.light, d.light, 4), tint: three(q.tint, d.tint, 2), stop: q.stop !== 'out', off: [C.LIGHT, C.TINT].filter((x) => (q.out || '').split(',').includes(x === C.LIGHT ? 'light' : 'tint')), step: clamp(parseInt(q.step, 10) || 4, 1, 64) };
    if (new Set(S.p.light).size > 1) S.together = false;
  }
  stale = true;
}
/** Write the address a quarter of a second after the last change: a browser refuses a page that does it on every frame of a drag. */
function write() {
  clearTimeout(later);
  later = setTimeout(() => { if (location.hash !== wrote) ask(); else if (S.held) write(); else { history.replaceState({ own: true }, '', address()); wrote = location.hash; } }, 250);
}
addEventListener('hashchange', () => ask());
addEventListener('keydown', (ev) => { if ((ev.metaKey || ev.ctrlKey) && ev.key === 'z' && !ev.target.closest('input[type=text]')) { ev.preventDefault(); undo(); } });

// ---------------------------------------------------------------------------------------------------- one frame
let asked = 0, last = 0;
const ask = () => { asked ||= requestAnimationFrame(frame); };
function frame(t) {
  asked = 0;
  if (location.hash !== wrote) read();                             // here, not in hashchange: a frame can come between a click on a link and that event
  if (S.ch !== LOOP && S.p.step !== 4) { S.p.step = 4; stale = true; }
  if (stale) { stale = false; build(); }
  if (shown !== S.ch || (CHAPTERS[S.ch - 1].remake && from !== now.key)) open();
  if (S.play) { S.turn = Math.min(1, S.turn + Math.min(50, t - last) / 9000); if (S.turn >= 1) S.play = false; }     // nine seconds from top to bottom
  last = t;
  stage(); show(); tell();
  if (address() !== wrote) write();
  if (S.play) ask();
}
new ResizeObserver(() => $('#stage').style.setProperty('--tall', $('#stage').offsetHeight + 'px')).observe($('#stage'));
newPhoto(); ask();
