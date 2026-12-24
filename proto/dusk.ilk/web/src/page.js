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
const WIDE = matchMedia('(min-width:1000px)');                    // page.css has the same number: two columns from here on
const ARROWS = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] };
const POINT = matchMedia('(hover: none)').matches ? 'Tap' : 'Point at';
const many = (n, one) => count(n) + ' ' + one + (n === 1 ? '' : 's');

// ---------------------------------------------------------------------------------------------------- the state
const GAUSS = Array.from({ length: 35 }, (_, i) => +(Math.exp(-(((i % 7) - 3) ** 2 + ((i / 7 | 0) - 2) ** 2) / 2.6)).toFixed(2));
const fresh = () => JSON.parse(JSON.stringify(C.DRAFT));
const S = { ch: 1, p: fresh(), together: true, split: 0.36, at: [0.262, 0.285], turn: 0.46, tick: 2, line: 0, hot: null, show: null, look: 'soften', cells: GAUSS, strength: 1, dot: 5 * 32 + 9, brush: 1 };
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
/** Change the program, or anything else in the state, and draw it on the next refresh. */
const edit = (q) => { Object.assign(S.p, q); stale = true; ask(); };
const set = (q) => { Object.assign(S, q); ask(); };
/** Undo and Start over act on what the chapter shows: the neural chip's table there, the program everywhere else. */
const HELD = { program: ['p'], table: ['look', 'cells', 'strength'] }, past = { program: [], table: [] }, kind = () => (CHAPTERS[S.ch - 1].stage === 'dots' ? 'table' : 'program');
const as = (k = kind()) => JSON.stringify(HELD[k].map((x) => S[x])), START = { program: as('program'), table: as('table') };
const back = (s) => { JSON.parse(s).forEach((v, i) => { S[HELD[kind()][i]] = v; }); stale = true; ask(); };
/** Remember things as they stand, before a change. A drag calls this once, when it starts. */
const keep = () => { const q = past[kind()], s = as(); if (q[q.length - 1] !== s) q.push(s); };
const undo = () => { const q = past[kind()]; while (q.length) { const s = q.pop(); if (s !== as()) return back(s); } ask(); };

// ---------------------------------------------------------------------------------------------------- the machines
const M = new C.Machine();
let photo = { W: 960, H: 600, px: scene(960, 600), own: false };
let now = null, stale = true;
const size = () => photo.W * photo.H;

/** Assemble the program from its lines and hand it to the browser: what is on the page is what runs. */
function build() {
  const steps = C.wasmSteps(DATA, S.p), lines = steps.flatMap((s) => s.lines), { bytes, rows } = C.assemble(lines);
  now = { steps, lines, bytes, rows, run: M.load(bytes), key: JSON.stringify(S.p), published: bytes.length === DATA.published.length && DATA.published.every((x, i) => x === bytes[i]) };
  now.check = S.p.step === 4 ? M.check(now.run, S.p) : null;
}
/** The photo through a program, stopped at pixel `end`: the bytes, in the memory the program wrote. */
function dusk(run, end = size()) {
  M.room(size() + 16); M.bytes.set(photo.px, C.BASE);
  const t = performance.now(); run(C.BASE, C.BASE + 4 * end); now.took = performance.now() - t;
  return new Uint8ClampedArray(M.memory.buffer, C.BASE, 4 * size());
}
const cache = new Map();
const once = (key, f) => { if (!cache.has(key)) { if (cache.size > 40) cache.clear(); cache.set(key, f()); } return cache.get(key); };

const LESS = { '× light': (q) => ({ ...q, off: [...q.off, '× light'] }), '× tint': (q) => ({ ...q, off: [...q.off, '× tint'] }), 'stop at 255': (q) => ({ ...q, stop: false }) };
/** What a step does to this photo: run the program without it, and see which pixels would be other pixels. */
const without = (name) => once(now.key + name + photo.own + photo.H, () => {
  const whole = (d) => new Uint32Array(d.buffer, d.byteOffset, d.length / 4), a = whole(dusk(now.run).slice()), b = whole(dusk(M.load(C.assemble(C.wasmSteps(DATA, LESS[name](S.p)).flatMap((s) => s.lines)).bytes)));
  const img = new ImageData(photo.W, photo.H), out = whole(img.data), [HIT, REST] = whole(Uint8ClampedArray.of(64, 235, 255, 160, 0, 0, 0, 110)); let n = 0;
  for (let i = 0; i < a.length; i++) { const hit = a[i] !== b[i]; n += hit; out[i] = hit ? HIT : REST; }
  return { n, img };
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
  const k = Math.max(1, Math.ceil(8 / Math.max(last, 0.2))), got = [];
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
  const drop = (back) => { if (!held) return; if (back) to(held.from); held = null; S.held = false; e.classList.remove('held'); stale = true; ask(); };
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
const RGB = ['red', 'green', 'blue', 'solid'], LANE = 'RGBA';
const light = (i) => number({ name: 'light, ' + RGB[i], cls: LANE[i], max: 4, hot: 'light' + i, home: C.PUBLISHED.light[i], get: () => S.p.light[i], put: (v) => edit({ light: S.p.light.map((x, k) => (S.together || k === i ? v : x)) }) });
const tint = (i) => number({ name: 'tint, ' + RGB[i], cls: LANE[i], max: 2, px: 3, hot: 'tint' + i, home: C.PUBLISHED.tint[i], get: () => S.p.tint[i], put: (v) => edit({ tint: S.p.tint.map((x, k) => (k === i ? v : x)) }) });
const pace = () => number({ name: 'bytes to the next pixel', whole: true, min: 1, max: 64, step: 1, px: 14, home: 4, get: () => S.p.step, put: (v) => edit({ step: v }) });

// ---------------------------------------------------------------------------------------------------- the program on the page
const WHY = {
  'pick up one pixel': 'red, green, blue, solid',
  'give each colour room': 'so that it can pass 255',
  '× light': 'every colour up',
  'stop at 255': 'cut what is above',
  '× tint': 'each colour down, red least',
  round: 'back to whole numbers',
  'pack into four bytes': 'and stop at 255',
  'put it back': 'over the old pixel',
  'next pixel': 'move on, and unless this is the end, go round again',
};
const closing = (l) => /^\s*(end|\))$/.test(l);
/** A line of code. Pointing at it, or tapping it, says in words what it does. */
const line = (isa, s, nums) => {
  const e = h('span.l', { 'data-isa': isa, 'data-line': s.trim() });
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
    const all = C.wasmSteps(DATA, { ...S.p, off: [], stop: S.p.stop || cut }), gone = (n) => (n === 'stop at 255' ? !S.p.stop : S.p.off.includes(n));
    let fold = null;
    const away = (lines, name, other) => {                        // plumbing: folded with its line count, one press away
      if (!fold) { fold = { names: [], n: 0, code: h('div.code'), head: h('summary') }; root.append(h('details.fold', null, fold.head, fold.code)); }
      if (name) fold.names.push(name);
      fold.n += lines.length; fold.code.append(...lines.map((l) => line('wasm', l)));
      fold.head.textContent = (fold.names.length ? fold.names.join(', ') : other) + ' (' + many(fold.n, 'line') + ')';
    };
    for (const s of all) {
      if (!open(s.name)) { away(s.lines, WHY[s.name] && s.name, 'setting up'); continue; }
      fold = null;
      if (gone(s.name) && !cut) continue;
      const out = gone(s.name), of = { '× light': light, '× tint': tint }[s.name], ns = of && !out ? [0, 1, 2].map(of) : s.name === 'next pixel' ? [pace()] : null;
      if (ns) nums.push(...ns);
      const vals = walk && !out ? values() : null, e = h('div.step' + (of ? '.nums' : '') + (out ? '.gone' : ''), null,
        h('div.name', null, h('span', null, s.name, ' ', h('span.why', null, WHY[s.name] || ''))), h('div.code', null, s.lines.filter((l) => !closing(l)).map((l) => line('wasm', l, ns && /f32x4 [\d.]|i32\.const \d/.test(l) ? ns : null))), vals);
      if (cut && LESS[s.name]) {
        const look = (on) => () => { if (!out && S.show !== (on ? s.name : null)) set({ show: on ? s.name : null }); };
        // a real move only: after a change the browser sends one for the row that slid under a hand at rest, and that would hide the result
        e.addEventListener('pointermove', (ev) => { if (ev.movementX || ev.movementY) look(true)(); }); e.addEventListener('pointerleave', look(false));
        e.addEventListener('click', (ev) => { if (!ev.target.closest('button,.grip')) look(true)(); });
        e.addEventListener('focusin', (ev) => { if (ev.target.matches('.cut:focus-visible')) look(true)(); }); e.addEventListener('focusout', look(false));      // the keyboard points by coming to the button
        e.firstChild.append(h('button.btn.cut', { on: { click: () => { keep(); S.show = null; at = s.name; edit(s.name === 'stop at 255' ? { stop: out } : { off: out ? S.p.off.filter((x) => x !== s.name) : [...S.p.off, s.name] }); } } }, out ? 'Put it back' : 'Take it out'));
      }
      if (link && s.name === '× light') e.firstChild.append(link);
      root.append(e); rows.push({ name: s.name, e, vals });
      if (s.lines.some(closing)) away(s.lines.filter(closing), null, 'closing up');
    }
    if (at) { rows.find((r) => r.name === at)?.e.querySelector('.cut')?.focus({ preventScroll: true }); S.show = null; }      // and what the change did comes before what the step does
    at = null;
  }
  const show = () => {
    const is = JSON.stringify([S.p.stop, S.p.off]);
    if (is !== shape) { shape = is; make(); }
    nums.forEach((n) => n.show());
    for (const r of rows) r.e.classList.toggle('lit', S.show === r.name);
    if (!walk) return;
    const { trail, out } = C.walk(M, now.steps, pixel());
    let before = null;
    for (const r of rows) if (r.vals) { const own = trail.filter((t) => t.step === r.name), four = own.length ? own[own.length - 1].four : out; r.vals.show(four, before); before = four; }
  };
  return [root, show];
}
const place = () => [Math.floor(clamp(S.at[0], 0, 0.9999) * photo.W), Math.floor(clamp(S.at[1], 0, 0.9999) * photo.H)];
const pixel = () => { const [x, y] = place(), i = 4 * (y * photo.W + x); return [...photo.px.subarray(i, i + 4)]; };

// ---------------------------------------------------------------------------------------------------- pieces the chapters share
/** Every byte of the program. The numbers' own bytes are underlined, and lit while you hold the number. */
function hex() {
  const root = h('div.hex', { role: 'img', 'aria-label': 'All the bytes of the program' }); let cells = [];
  return [root, () => {
    if (cells.length !== now.bytes.length) { cells = [...now.bytes].map(() => h('i')); root.replaceChildren(...cells); }
    const mine = {};
    let row = 0;
    for (const s of now.steps) {
      const k = { '× light': 'light', '× tint': 'tint' }[s.name];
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
      mark ? h('div.key', null, h('span'), h('span', { style: `padding-left:calc(${100 * FRAME / top}% + 6px)` }, 'one frame: 16.7 ms')) : '');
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
const copier = (label, text) => { const b = btn(label, async () => { try { await navigator.clipboard.writeText(text()); b.textContent = 'Copied'; } catch { b.textContent = 'The browser said no; use the file'; } setTimeout(() => { b.textContent = label; }, 1600); }); return b; };

// ---------------------------------------------------------------------------------------------------- the graphics chip
class Gpu {
  constructor(canvas) {
    const gl = this.gl = canvas.getContext('webgl2', { antialias: false, premultipliedAlpha: false, powerPreference: 'high-performance' }); this.canvas = canvas; this.made = new Map();
    if (!gl) throw new Error('no WebGL2');
    const info = gl.getExtension('WEBGL_debug_renderer_info'); this.name = String(gl.getParameter(info ? info.UNMASKED_RENDERER_WEBGL : gl.RENDERER));
    this.soft = /swiftshader|llvmpipe|softpipe|software|basic render/i.test(this.name);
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
    if (held) gl.uniform4fv(gl.getUniformLocation(q, 'n'), [...(S.p.off.includes('× light') ? [] : [...S.p.light, 1]), ...(S.p.off.includes('× tint') ? [] : [...S.p.tint, 1]), ...Array(8).fill(1)].slice(0, 4 * Math.max(k, 1)));
    gl.viewport(0, 0, W, H); gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  /** The picture the chip drew, first row on top. */
  read(W, H) {
    const gl = this.gl, b = new Uint8Array(4 * W * H), out = new Uint8Array(b.length); gl.readPixels(0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, b);
    for (let y = 0; y < H; y++) out.set(b.subarray(4 * W * y, 4 * W * (y + 1)), 4 * W * (H - 1 - y));
    return out;
  }
  /** Milliseconds for one picture of W × H: many draws, then one pixel read back, which waits for the chip to finish. */
  async time(W, H) {
    const key = 'gpu' + W; if (times.has(key)) return times.get(key);
    const gl = this.gl, tex = [0, 1].map(() => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA8, W, H); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST); return t; }), fb = gl.createFramebuffer(), px = new Uint8Array(4);
    const go = (k) => {
      gl.bindFramebuffer(gl.FRAMEBUFFER, fb); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex[1], 0); gl.bindTexture(gl.TEXTURE_2D, tex[0]);
      gl.useProgram(this.program(C.frag(DATA, S.p))); gl.viewport(0, 0, W, H); const t = performance.now();
      for (let i = 0; i < k; i++) gl.drawArrays(gl.TRIANGLES, 0, 3);
      gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); const d = performance.now() - t;
      gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.bindTexture(gl.TEXTURE_2D, this.tex); return d;
    };
    let k = 1, d = go(1); while (d < 12 && k < 4096) { k *= 2; d = go(k); await wait(0); }
    const got = []; for (let i = 0; i < 5; i++) { got.push(go(k) / k); await wait(0); }
    tex.forEach((t) => gl.deleteTexture(t)); gl.deleteFramebuffer(fb); times.set(key, got.sort((a, b) => a - b)[2]);
    return times.get(key);
  }
}
let gpu = null, gpuWhy = '';
function wakeGpu() { if (!gpu && !gpuWhy) try { gpu = new Gpu($('#gpu')); gpu.photo(photo.px, photo.W, photo.H); } catch (e) { gpuWhy = e.message; } return gpu; }

// ---------------------------------------------------------------------------------------------------- the chapters
const SIZES = [['this photo', null], ['Full HD', [1920, 1080]], ['4K', [3840, 2160]]];
const sized = (s) => (s ? s[0] * s[1] : size());
/** Time the program on the processor (and, when asked, on the graphics chip) at three sizes, one after the other, while the page stays alive. */
async function timeAll(withGpu) {
  const at = S.ch;
  for (const [name, s] of SIZES) {
    const key = 'cpu' + name + S.p.stop + S.p.off; if (S.ch !== at) return;
    if (!times.has(key)) { await time(key, now.bytes, sized(s)); ask(); }
  }
  if (withGpu && gpu) for (const [, s] of SIZES) { if (S.ch !== at) return; await gpu.time(...(s || [photo.W, photo.H])); ask(); }
}
const cpuTime = (name) => times.get('cpu' + name + S.p.stop + S.p.off);

const CHAPTERS = [
  { nav: 'A number', title: 'Change a number', stage: 'split', make() {
    const box = h('input', { type: 'checkbox', on: { change: (ev) => set({ together: ev.target.checked }) } }), link = h('label.small.link', null, box, 'move together'); box.checked = S.together;
    return page(
      p('A summer photo, turned to dusk. The program that does it is a short list of lines. These are the two steps that make the look.'),
      p('Take hold of a number and drag it sideways.', 'try'),
      program({ open: (n) => n === '× light' || n === '× tint', link }),
      live(() => `And this is the whole program, as your browser gets it: **${now.bytes.length} bytes**. The numbers you drag are in there, four bytes each. You are not changing a setting of the program. You are changing the program.`),
      hex(),
      p('**The words for it.** Each line is an **instruction**: one small thing to do. A number kept inside the program is a **constant**. The bytes are **machine code**.', 'word'));
  } },
  { nav: 'One pixel', title: 'Follow one pixel', stage: 'pick', make: () => page(
    p('A pixel is four numbers from 0 to 255: how much red, green and blue, and how solid it is. The program changes them step by step. ' + POINT + ' a line to read what it does.'),
    p('Move the ring in the photo. Try the bright cloud, then the dark trees. Where does a number pass 255, the most a pixel can hold?', 'try'),
    program({ open: PIXEL, walk: true }),
    p('Each bar is one colour, and the thin line in it is 255. These numbers are not a drawing: the program ran on that pixel, and stopped after every step to let you look.'),
    p('**The words for it.** Watching one thing go through a program, line by line, is a **trace**. Four numbers side by side in one box are a **vector**.', 'word')) },
  { nav: 'The culprit', title: 'Find the line that flattened the clouds', stage: 'hunt', make: () => page(
    p('By day the clouds have folds. At dusk they are one flat colour. One step of this program did that.'),
    live(() => (!S.p.stop ? '**The folds are back.** The stop came too early: it cut every bright number to the same 255 before the tint could bring it down. Packing stops at 255 as well, but after the tint, when few numbers are still that high.' :
      S.p.off.length ? 'That changes the look, but the clouds are still flat. Put it back, and try another.' : POINT + ' a step to see which pixels it changes. When you know which one it is, take it out.'), 'try', 'held'),
    program({ open: PIXEL, walk: true, cut: true }),
    p('**The words for it.** Cutting off what doesn’t fit is **clipping**. No later line can undo it, so where it happens matters as much as that it happens.', 'word')) },
  { nav: 'Four at once', title: 'Four at once', stage: 'full', make() {
    const all = C.oneSteps(DATA, S.p), red = all.filter((s) => s.name.startsWith('red')), wide = now.steps.filter((s) => PIXEL(s.name)), n = (q) => q.reduce((a, s) => a + s.lines.length, 0);
    const one = C.assemble(all.flatMap((s) => s.lines)).bytes, four = now.bytes, key = ' ' + S.p.stop + S.p.off; let same = null;
    (async () => {
      await wait(60);
      const run = (b) => dusk(M.load(b)).slice(), a = run(one), b = run(four); same = a.reduce((k, x, i) => k + (x !== b[i]), 0); ask();
      await time('one' + key, one, size()); ask(); await time('four' + key, four, size()); ask();
    })();
    return page(
      p('A pixel has three colours, and the program does the same to each. Written out, that is the same lines three times. Or once, on numbers that stand side by side.'),
      readable(h('div.sideby', null, h('div.head', null, `one number at a time: ${3 * n(red)} lines a pixel`), h('div.head', null, `four at once: ${n(wide)} lines a pixel`),
        h('div.code', null, red.flatMap((s) => s.lines).map((l) => line('wasm', l)), h('span', { style: 'font-family:system-ui' }, `then the same ${n(red)} lines for green, and again for blue`)), h('div.code', null, wide.flatMap((s) => s.lines).map((l) => line('wasm', l))))),
      live(() => (same === null ? '' : same ? `${count(same)} bytes of the two pictures differ.` : 'Both make the same picture, down to the last byte. The clock tells them apart:')),
      bars(() => [['one at a time', times.get('one' + key)], ['four at once', times.get('four' + key)]], false),
      live(() => { const a = times.get('one' + key), b = times.get('four' + key), r = a / b; return !a || !b ? '' : 'Timed just now on your machine, one after the other. ' + (r < 1.05 ? 'Here it makes no difference worth naming.' : `Four at once is **${r.toFixed(1)} times** as fast.` + (r > 4.2 ? ' That is more than four, and far more than the count of lines would give: lines don’t all take the same time.' : r < 3.4 ? ' Not quite four, because packing the numbers and unpacking them costs time too.' : '')); }),
      p('`f32x4` in a line says how many: four numbers with a decimal point. The last of the four is how solid the pixel is. It rides along, multiplied by 1.'),
      p('**The words for it.** One instruction on many numbers is **SIMD**. It is the cheapest speed there is: same chip, same picture, fewer lines.', 'word'));
  } },
  { nav: 'Round again', title: 'Round and round', stage: 'turn', make() {
    const range = h('input', { type: 'range', min: 0, max: 1000, 'aria-label': 'How far the loop has got', on: { input: () => { S.play = false; set({ turn: range.value / 1000 }); } } });
    const play = btn('Run it slowly', () => { S.play = !S.play; if (S.play && S.turn >= 1) S.turn = 0; ask(); });
    timeAll();
    return page(
      p('Everything so far was one pixel. The last lines of the program move on to the next one and go round again, until the end of the photo.'),
      p('Drag down the photo, or run it slowly, and watch the loop pass.', 'try'),
      [h('div.tools', null, play, range), () => { if (document.activeElement !== range || S.play) range.value = S.turn * 1000; play.textContent = S.play ? 'Stop' : 'Run it slowly'; }],
      program({ open: (n) => n === 'next pixel' }),
      live(() => { const k = Math.floor(S.turn * size()), left = size() - k; return `At pixel ${count(k)} of ${count(size())}. ` + (left ? 'Is this the end? No: go round again.' : 'Is this the end? Yes: the program is done.'); }),
      p('A pixel is 4 bytes, so the loop moves on by 4. Drag that 4 to 8, then to 5.', 'try'),
      live(() => (S.p.step === 4 ? '' : S.p.step % 4 ? `${many(S.p.step, 'byte')} is not a whole number of pixels, so the loop keeps landing in the middle of one and takes one colour for another. The program can’t tell. It does what the number says.` : `${S.p.step} bytes is ${S.p.step / 4} pixels, so only every ${S.p.step === 8 ? 'second' : S.p.step === 12 ? 'third' : S.p.step / 4 + 'th'} pixel is done.`)),
      h('h2', null, 'Does it keep up with a screen?'),
      p('One pixel is nothing. But a screen wants 60 pictures a second, so each has 16.7 ms.'),
      bars(() => SIZES.map(([name]) => [name, cpuTime(name)])),
      live(() => { const t = cpuTime('4K'); return t ? `Timed just now, on one core of your processor. ${t > FRAME ? 'A 4K video would stutter: the frame is over before the loop is.' : t > FRAME / 3 ? 'A 4K video would just fit, and leave little time for anything else.' : 'Even 4K fits here.'} The next chapters are about chips that share the work out.` : ''; }),
      p('**The words for it.** Lines that are run again and again are a **loop**; one time round is a **turn**, or an iteration.', 'word'));
  } },
  { nav: 'The chip’s own', title: 'The chip’s own words', stage: 'pick', make() {
    const wasm = C.steps(DATA.wasm), root = readable(h('div.sideby')), range = h('input', { type: 'range', min: 0, 'aria-label': 'Which line has just run', on: { input: () => set({ line: +range.value }) } });
    const hand = values(), boxes = [['v0', 'the pixel in hand', hand], ['v1', 'the light'], ['v2', 'the tint'], ['x0', 'where we are'], ['x1', 'pixels left']].map(([k, what, e]) => ({ k, e: h('div.box' + (e ? '.wide' : ''), null, h('span.what', null, h('b', null, k), ' ' + what), e || h('span.val')) }));
    const step = (by) => btn(by < 0 ? 'Back' : 'Next line', () => set({ line: clamp(S.line + by, 0, +range.max) }));
    const code1 = h('code'), said = h('b'), stepper = h('div', { role: 'status' }, h('div.tools', null, step(-1), step(1), range), h('div.now', null, code1, said), h('div.boxes', null, boxes.map((b) => b.e))); let made = '', code = [], at = -1;
    const show = () => {
      const all = C.armSteps(DATA, S.p), key = JSON.stringify([S.p.light, S.p.tint]);
      if (key !== made) {
        made = key; code = []; let n = 0; root.replaceChildren(h('div.head', null, 'WebAssembly, which your browser translates'), h('div.head', null, 'Arm: what phones and newer Macs run'));
        for (const s of all) {
          const mine = s.lines.map((l) => { const e = line('a64', /^L\d+:$/.test(l) ? '' : l); if (!/^L\d+:$/.test(l)) code[n++] = e; else { e.textContent = l; e.removeAttribute('data-line'); } return e; });
          const w = s.name ? wasm.filter((q) => q.name === s.name) : wasm.slice(0, wasm.findIndex((q) => q.name === 'pick up one pixel')); const left = h('div.code', null, w.flatMap((q) => q.lines).filter((l) => !closing(l)).map((l) => line('wasm', l))); root.append(h('div.name', null, { '': 'set up', light: 'the numbers for the light', tint: 'the numbers for the tint' }[s.name] || s.name), s.name ? left : h('details', null, h('summary', null, many(w.reduce((a, q) => a + q.lines.length, 0), 'line') + ' that tell the browser what this is'), left), h('div.code', null, mine));
        }
      }
      const runs = [...C.arm(all, pixel(), 1)], r = runs[Math.min(S.line, runs.length) - 1], q = runs[Math.min(S.line, runs.length) - 2]; range.max = runs.length; range.value = S.line;
      code.forEach((e, i) => e.classList.toggle('on', !!r && r.n === i));
      if (at !== S.line) { if (at >= 0 && r && WIDE.matches) code[r.n].scrollIntoView({ block: 'nearest' }); at = S.line; }      // the line that ran stays in sight; the buttons beside it don’t move
      const val = (t, k) => (!t ? '–' : k === 'x0' ? (t.x[0] ? 'the next pixel' : 'the ringed pixel') : k === 'x1' ? String(t.x[1]) : k === 'x2' ? '' : t.v[+k[1]].map((x) => (Math.abs(x - Math.round(x)) < 0.005 ? Math.round(x) : +x.toFixed(2))).join('  '));
      for (const b of boxes) { const a = r ? val(r, b.k) : val(null), z = q ? val(q, b.k) : '–'; b.e.classList.toggle('new', !!r && a !== z); if (b.k === 'v0') { hand.style.visibility = r && r.v[0].some((x) => x) ? 'visible' : 'hidden'; if (r) hand.show(r.v[0], q && q.v[0]); } else b.e.lastChild.textContent = /^(0 {2}){3}0$/.test(a) ? 'empty' : a; }
      code1.textContent = r ? r.line : '–'; said.textContent = r ? (C.MC.say('a64', r.line) || '') + (r.wrote && !(q && q.wrote) ? '. The new pixel is in the photo.' : '') : 'Nothing has run yet. Take the first line.';
    };
    return page(
      p('The lines so far are WebAssembly: machine code for any browser, which turns it into your chip’s own. Here is the same program written straight for Arm chips. Nothing translates this one.'),
      p(WIDE.matches ? 'Take it line by line, under the photo. The boxes there hold what the lines work on; the pixel is the one in the ring.' : 'Take it line by line. The boxes hold what the lines work on; the pixel is the one in the ring.', 'try'),
      live(() => (S.p.stop ? 'Your program still has the early stop from chapter 3. These lines don’t, so a bright pixel ends differently here than in the ring.' : '')),
      aside(stepper), [null, show],
      root,
      p('The same steps in the same order. What differs is where things are kept: WebAssembly puts them on a pile and takes them off again, an Arm line names the boxes it reads and the box it fills.'),
      p('Here the page works the Arm lines out itself, one by one. On real chips, an M4 and an M1, this listing gave the right answer for every one of the 1,024 cases there are.', 'small'),
      p('**The words for it.** The boxes are **registers**. A chip has only a few dozen, and they are the fastest place there is.', 'word'));
  } },
  { nav: 'All at once', title: 'Everyone at once', stage: 'gpu', make() {
    wakeGpu(); let diff = null, was = '', asleep = 0;
    const src = h('div.code', { style: 'font:14px/2 var(--mono);white-space:pre-wrap;overflow-wrap:anywhere' }); let shape = null, nums = [];
    const code = () => {
      const is = JSON.stringify([S.p.stop, S.p.off]);
      if (is !== shape) {
        shape = is; nums = []; src.replaceChildren(...C.frag(DATA, S.p).split('\n').filter((l) => /^ {2}\S/.test(l)).map((l) => {
          const k = /\*= vec4/.test(l) ? (S.p.off.includes('× light') || nums.length ? tint : light) : null; if (!k) return h('div', null, l.trim());
          const mine = [0, 1, 2].map(k); nums.push(...mine); return h('div', null, 'px *= vec4(', mine.flatMap((n, i) => (i ? [', ', n] : [n])), ', 1.0);');
        }));
      }
      nums.forEach((n) => n.show());
      if (gpu && now.key !== was && !S.held) { was = now.key; diff = null; clearTimeout(asleep); asleep = setTimeout(() => { gpu.draw(photo.W, photo.H); const a = gpu.read(photo.W, photo.H), b = dusk(M.load(C.assemble(C.wasmSteps(DATA, { ...S.p, step: 4 }).flatMap((s) => s.lines)).bytes)); let n = 0, far = 0; for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) { n++; far = Math.max(far, Math.abs(a[i] - b[i])); } diff = [n, far]; ask(); }, 120); }
    };
    if (gpu) timeAll(true); else timeAll();
    const chip = ['which pixel am I: across', 'and down', 'pick up my pixel', 'wait for it', 'red × 1.28', 'green × 0.784', 'blue × 0.72', 'put it in the new photo', 'done'];
    const cells = 12, order = h('div.order'), ticks = h('input', { type: 'range', min: 0, 'aria-label': 'Moments', on: { input: () => set({ tick: +ticks.value }) } });
    const drawOrder = () => {
      const [, y] = place(), cols = [(c) => c, (c, i) => c * S.p.light[i], ...(S.p.stop ? [(c, i) => Math.min(255, c * S.p.light[i])] : []), (c, i) => (S.p.stop ? Math.min(255, c * S.p.light[i]) : c * S.p.light[i]) * S.p.tint[i]], n = cols.length, sample = Array.from({ length: cells }, (_, i) => { const o = 4 * (y * photo.W + Math.floor((i + 0.5) / cells * photo.W)); return [...photo.px.subarray(o, o + 3)]; });
      ticks.max = cells * n; ticks.value = Math.min(S.tick, cells * n);
      const names = ['day', '× light', ...(S.p.stop ? ['stop'] : []), '× tint'], grid = (done) => h('div.cells', { style: `grid-template-columns:repeat(${n},1fr)` }, names.map((t) => h('span', null, t)), sample.flatMap((c, r) => cols.map((f, k) => h('i', { style: done(r, k) ? `background:rgb(${c.map((x, i) => Math.round(clamp(f(x, i), 0, 255))).join(' ')})` : null }))));
      order.replaceChildren(h('div', null, p('**Processor**: one pixel, all its steps, then the next pixel'), grid((r, k) => r * n + k < S.tick)), h('div', null, p('**Graphics chip**: all pixels, one step, then the next step'), grid((r, k) => k < S.tick)));
    };
    return page(
      p('A processor goes round once for every pixel. A graphics chip is built for the same small job on very many things: every pixel gets its own copy of these lines, and thousands run at the same time. So there is no loop to write.'),
      [src, code],
      p('Drag a number. The photo is now drawn by your graphics chip.', 'try'),
      live(() => (!gpu ? 'This browser gives the page no graphics chip (' + gpuWhy + '), so the photo is still the processor’s.' : diff === null ? 'Comparing the two pictures…' : diff[0] ? `${count(diff[0])} of ${count(4 * size())} bytes differ from the processor’s picture, by ${diff[1]} at most: near a half, two chips may round to different sides.` : `Its picture and the processor’s are the same, all ${count(4 * size())} bytes.`) + (gpu && gpu.soft ? ' (This browser has no graphics chip to use and imitates one, so its times below say nothing about a real one.)' : '')),
      h('h2', null, 'The same work, in another order'), [h('div', null, order, ticks), drawOrder],
      live(() => { const n = 3 + (S.p.stop ? 1 : 0); return S.tick >= n * cells ? 'Both are done.' : S.tick >= n ? `After ${many(S.tick, 'moment')} the graphics chip has been done for a while. The processor has finished ${many(Math.floor(S.tick / n), 'pixel')} of ${cells}.` : `After ${many(S.tick, 'moment')}, every pixel is equally far on the right.`; }, 'small'),
      p('What you give up is order. No pixel can ask what its neighbour has become, because it may not have happened yet.'),
      h('h2', null, 'Does it keep up?'),
      bars(() => SIZES.flatMap(([name, s]) => [[name + ', processor', cpuTime(name)], ...(gpu ? [[name + ', graphics chip', times.get('gpu' + (s ? s[0] : photo.W))]] : [])])),
      h('h2', null, 'What the chip gets'),
      p('A browser won’t take this chip’s machine code from you. So here something does stand in between: the browser and the chip’s driver write it, from the lines above. These nine are what a driver wrote on an Apple M1, for a twin of this program that picks up its pixel and puts it back by itself. It had multiplied light and tint together before the chip saw them.'),
      h('div.sideby', null, DATA.gpu.comp.flatMap(([, s], i) => [h('div.code', null, s), h('div.head', null, chip[i])])),
      p('**The words for it.** A small program that every pixel runs is a **shader**. Handing the work out like this is **running in parallel**.', 'word'));
  } },
  { nav: 'The table', title: 'The numbers are the program', stage: 'dots', make: neural },
  { nav: 'Take it', title: 'Take it with you', stage: 'split', make: leave },
];

// ---------------------------------------------------------------------------------------------------- the neural chip
const NAMES = { keep: 'Keep', mirror: 'Mirror', soften: 'Soften', smear: 'Smear', painted: 'Your own' };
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
  const grid = h('div.paint', { role: 'group', 'aria-label': 'How much a new dot takes from the old dots around it. Arrow keys move, Enter paints.' }), tab = h('canvas', { width: 512, height: 512, role: 'img', 'aria-label': 'The whole table: 512 rows, one for each new dot' });
  let painting = false, drawn = '';
  const paint = (i) => { const cells = S.look === 'painted' ? [...S.cells] : Array.from({ length: 35 }, (_, k) => (C.LOOKS[S.look] ? +C.LOOKS[S.look]((k % 7) - 3, (k / 7 | 0) - 2).toFixed(2) : k === 17 ? 1 : 0)); cells[i] = S.brush; set({ look: 'painted', cells }); };
  const cell = Array.from({ length: 35 }, (_, i) => h('button', { type: 'button', on: { pointerdown: (ev) => { ev.preventDefault(); keep(); painting = true; ev.target.releasePointerCapture?.(ev.pointerId); paint(i); }, click: (ev) => { if (!ev.detail) { keep(); paint(i); } }, focus: () => { cell.forEach((e, k) => { e.tabIndex = k === i ? 0 : -1; }); } } })); grid.append(...cell); cell.forEach((e, i) => { e.tabIndex = i === 17 ? 0 : -1; });
  grid.addEventListener('keydown', (ev) => { const by = ARROWS[ev.key], i = cell.indexOf(ev.target); if (!by || i < 0) return; ev.preventDefault(); cell[7 * clamp((i / 7 | 0) + by[1], 0, 4) + clamp(i % 7 + by[0], 0, 6)].focus(); });
  grid.addEventListener('pointermove', (ev) => { painting &&= ev.buttons > 0; if (!painting) return; const at = document.elementFromPoint(ev.clientX, ev.clientY), i = cell.indexOf(at); if (i >= 0 && (S.look !== 'painted' || S.cells[i] !== S.brush)) paint(i); });
  const looks = h('div.tools', { role: 'group', 'aria-label': 'Look' }, Object.keys(NAMES).map((k) => btn(NAMES[k], () => { keep(); set({ look: k }); }, { 'data-k': k })));
  const brushes = h('div.tools', { role: 'group', 'aria-label': 'Paint with' }, h('span.small', null, 'paint with'), [1, 0.5, 0, -0.5].map((v) => btn(v < 0 ? '−½' : v === 0.5 ? '½' : String(v), () => set({ brush: v }), { 'data-b': v })));
  const much = number({ name: 'strength', min: 0, max: 2, step: 0.01, px: 3, home: 1, get: () => S.strength, put: (v) => set({ strength: v }) });
  const show = () => {
    for (const b of looks.children) b.setAttribute('aria-pressed', b.dataset.k === S.look);
    for (const b of brushes.querySelectorAll('button')) b.setAttribute('aria-pressed', +b.dataset.b === S.brush);
    much.show(); const f = LOOK();
    cell.forEach((e, i) => { const dx = (i % 7) - 3, dy = (i / 7 | 0) - 2, v = f ? f(dx, dy) : 0; e.textContent = v ? String(+v.toFixed(2)).replace(/^(-?)0\./, '$1.') : ''; e.className = (i === 17 ? 'mid ' : '') + (v < 0 ? 'neg' : v > 0.45 ? 'dark' : ''); if (v > 0) e.dataset.v = ''; else delete e.dataset.v; e.style.setProperty('--p', clamp(v, 0, 1)); e.setAttribute('aria-label', `${dx} across, ${dy} down: ${+v.toFixed(2)}`); });
    const w = theTable(), key = S.look + S.cells; const x = tab.getContext('2d');
    if (key !== drawn) {
      drawn = key; let top = 0; for (const v of w) top = Math.max(top, Math.abs(v));
      const img = tab.img = x.createImageData(512, 512), d = img.data;
      for (let i = 0; i < w.length; i++) if (w[i]) { const a = Math.sqrt(Math.abs(w[i]) / top), k = 4 * i; if (w[i] < 0) { d[k] = 255; d[k + 1] = 90; d[k + 2] = 50; d[k + 3] = 60 + 195 * a; } else { d[k] = 128; d[k + 1] = 110; d[k + 2] = 160; d[k + 3] = 70 + 185 * a; } }
    }
    x.putImageData(tab.img, 0, 0); x.fillStyle = '#ff7a45'; x.fillRect(0, S.dot - 1, 512, 3);
  };
  return page(
    p('A neural chip doesn’t take a list of lines. It has one set-up, and a table of numbers. Every new dot listens to all 512 old dots, and the table says how much to each.'),
    [looks, show],
    p('Choose one, then point at a dot in the new picture: the old picture shows which dots it listens to. The pattern below says the same thing for every dot. Paint one of your own.', 'try'),
    h('div.pair', null, h('div', null, h('p.small', null, 'what a dot takes from its neighbours'), grid, brushes, h('p.small', null, 'strength ', much)), h('div', null, h('p.small', null, 'the whole table: a row for each new dot, 512 × 512 numbers'), tab)),
    live(() => { const r = recorded(); return r ? `The new picture is what an M1’s neural chip answered, recorded ${DATA.npu.on}: ${count(C.DOTS * C.DOTS)} multiplications for each colour in **${ms(r.ms)}**.` : 'The new picture is worked out in this page, from the same table and by the same rule. Four looks at strengths 0.5, 1 and 1.5 were recorded on an M1; there the rule held within 0.002 of full brightness.'; }),
    p('Look at what stayed the same: the set-up is 4,736 bytes, and it is the same for every look here. You change what this program does without touching a line of it.'),
    p('You painted 35 numbers and the page copied them into every row. Training a model is the same act without the painting: a computer nudges the numbers in the table, over and over, until the answers fit the examples.'),
    p('**The words for it.** The numbers in the table are **weights**. Going through the table row by row is a **matrix multiplication**, and it is most of what a neural chip does.', 'word'));
}

// ---------------------------------------------------------------------------------------------------- the last chapter
function leave() {
  const where = (cell) => [...new Set(DATA.cells.filter(([c]) => c === cell).map(([, at]) => ({ 'darwin-arm64': 'an M4', 'linux-aarch64': 'an M1', 'linux-x86_64': cell.endsWith('vulkan') ? 'a GTX 1080' : 'a PC' }[at])))].join(' and ');
  const wasm = () => now.bytes, name = () => (now.published ? 'dusk' : 'my-dusk');
  const whole = h('section', { id: 'whole' }), mc = h('ilk-mc', { isa: 'wasm', cell: 'dusk' });
  mc.textContent = ''; for (const s of C.steps(DATA.wasm)) { if (s.name) mc.append(h('ilk-note', null, s.name)); mc.append((s.name ? '\n' : '') + s.lines.join('\n') + '\n'); }
  whole.append(h('h2', null, 'The whole program, and its story'),
    p('Here is all of it, nothing folded. A language model read the lines and told what they do for someone. Then it left a comment on every few lines, with the number of the part of the story they belong to. ' + POINT + ' a part of the story to see the lines that do it, or ' + (POINT === 'Tap' ? '' : 'at ') + 'a line to see its part. Every listing in ILK can carry one, so this is also how you read a program that isn’t yours.'), mc);
  $('main').after(whole); if (mc.lines) mc.showStory(DATA.maps.wasm); else document.addEventListener('DOMContentLoaded', () => mc.showStory(DATA.maps.wasm), { once: true });
  return page(
    live(() => (now.published ? 'You have the published program: 1.6 for the light; 0.8, 0.49 and 0.45 for the tint.' : 'This is your version. ' + (!now.check ? 'Its loop doesn’t go pixel by pixel, so the page can’t check it one input at a time.' : now.check[1] ? 'The page has tried it on every input there is, and some come out wrong, so don’t take it with you yet.' : 'The page has tried it on every input there is, and it does what its steps say.')) + ' Which chip you want depends on the job.'),
    h('div.take', null, h('h2', null, 'A picture now and then: the processor'), p('It starts at once and works everywhere. Nothing to set up.'),
      h('div.tools', null, copier('Copy for a web page', () => C.snippet(wasm())), btn('Save the .wasm', () => save(name() + '.wasm', wasm(), 'application/wasm')), btn('Save the listing', () => save(name() + '.ilk.wasm.htm', C.listing(now.steps), 'text/html'))),
      p(`The published lines for Arm chips ran on ${where('dusk/aarch64')}: every input there is, none wrong. The listing is the program as text; \`ilk fmt\` reads it.`, 'small')),
    h('div.take', null, h('h2', null, 'Every frame of a video: the graphics chip'), p('Even a 4K frame is little work for it, and your processor stays free for the rest.'),
      h('div.tools', null, copier('Copy the shader', () => C.frag(DATA, S.p)), btn('Save the shader', () => save(name() + '.frag', C.frag(DATA, S.p), 'text/plain'))),
      p(`The published shader ran on an M1, and the same program in ILK’s Vulkan form on ${where('dusk/vulkan')}: every input there is, none wrong.`, 'small')),
    h('div.take', null, h('h2', null, 'A look you can only show, not say: the neural chip'), p('When there is no rule to write down, but plenty of before and after, let a table learn it.'),
      h('div.tools', null, btn('Save the program for an M1', () => save(`look-${S.look}.anec`, C.anec(DATA.form, theTable(), S.strength), 'application/octet-stream')), h('span.small', null, `“${NAMES[S.look]}”, strength ${C.num(S.strength)}, from the last chapter`)),
      p(`Honest limits: this file runs on an M1 under Linux, with its open driver, on pictures of ${C.ACROSS} × ${C.DOWN} dots. macOS takes no such file; there Apple’s Core ML writes it for you.`, 'small')),
    live(() => (now.published ? '' : 'What was measured on those chips is the published program. Yours has other numbers in the same places; run it before you rely on it.'), 'small'));
}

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
const MODES = { split: 'move split', pick: 'move pick', hunt: 'move pick', full: '', turn: 'move turn', gpu: '', dots: '' };
/** Draw the photo as the chapter wants it. */
function stage() {
  const mode = CHAPTERS[S.ch - 1].stage, x = view.getContext('2d'), n = size(), end = mode === 'turn' ? Math.floor(S.turn * n) : n;
  pic.className = MODES[mode]; pic.hidden = mode === 'dots'; dots.hidden = mode !== 'dots';
  split.hidden = mode !== 'split'; ring.hidden = mode !== 'pick' && mode !== 'hunt'; mask.hidden = !(mode === 'hunt' && S.show);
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
    hunt: hit ? `Bright: the ${count(hit.n)} of ${count(n)} pixels that would look different without “${S.show}”.` : POINT + ' a step to see which pixels it changes. The ring is the pixel in the numbers.',
    full: 'The photo as this program leaves it.', turn: 'Drag down the photo: the loop goes left to right, top to bottom, like reading.', gpu: gpu ? 'Drawn by: ' + gpu.name.replace(/^ANGLE \(|\)$/g, '') : '' }[mode];
}
const small = { old: h('canvas', { width: 32, height: 16 }), new: h('canvas', { width: 32, height: 16 }), ear: h('canvas', { width: 640, height: 320 }), mark: h('canvas', { width: 640, height: 320 }) };
dots.append(h('div', null, h('p', null, h('b', null, 'New picture.'), ' ' + POINT + ' a dot.'), h('div.on', { id: 'newdots', tabindex: 0, role: 'slider', 'aria-label': 'The chosen dot of the new picture. Arrow keys move it.' }, small.new, small.mark)), h('div', null, h('p', null, h('b', null, 'Old picture.'), ' Outlined: the dots it listens to.'), h('div.on', null, small.old, small.ear)));
function drawDots() {
  const put = (c, b) => { const img = new ImageData(32, 16); for (let i = 0; i < C.DOTS; i++) img.data.set([b[3 * i], b[3 * i + 1], b[3 * i + 2], 255], 4 * i); c.getContext('2d').putImageData(img, 0, 0); };
  put(small.old, theDots()); put(small.new, newDots());
  const w = theTable().subarray(S.dot * C.DOTS, (S.dot + 1) * C.DOTS), top = Math.max(...w.map(Math.abs), 1e-9), e = small.ear.getContext('2d'), k = small.mark.getContext('2d');
  e.clearRect(0, 0, 640, 320); k.clearRect(0, 0, 640, 320);
  w.forEach((v, j) => { const a = Math.abs(v) / top; if (a < 0.02) return; const x = 20 * (j % 32), y = 20 * (j / 32 | 0); e.lineWidth = 1 + 3 * a; e.strokeStyle = v < 0 ? `rgb(255 80 40/${0.35 + 0.65 * a})` : `rgb(255 255 255/${0.3 + 0.7 * a})`; e.strokeRect(x + 2, y + 2, 16, 16); });
  for (const [s, l] of [['#000a', 6], ['#fff', 3]]) { k.lineWidth = l; k.strokeStyle = s; k.strokeRect(20 * (S.dot % 32) + 1, 20 * (S.dot / 32 | 0) + 1, 18, 18); }
  cap.textContent = `${C.ACROSS} × ${C.DOWN} dots: the photo, made small enough for one table.`; $('#newdots').setAttribute('aria-valuetext', `dot ${S.dot % 32 + 1} of 32 across, ${(S.dot / 32 | 0) + 1} of 16 down`);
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
const facts = { size: h('span'), time: h('span'), check: h('span'), pub: h('span.small', { style: 'flex-basis:100%' }) }, bUndo = btn('Undo', undo), bOver = btn('Start over', () => { keep(); back(START[kind()]); });
$('#facts').before(h('div', { id: 'aside' }));
$('#facts').append(facts.size, facts.time, facts.check, facts.pub, h('div.do', null, bUndo, bOver, btn('Use your own photo', () => file.click()), file));
function tell() {
  bUndo.disabled = !past[kind()].some((s) => s !== as()); bOver.disabled = as() === START[kind()];
  if (CHAPTERS[S.ch - 1].stage === 'dots') { facts.size.textContent = '4,736 bytes of set-up, 524,288 bytes of table'; facts.time.textContent = facts.check.textContent = facts.check.className = facts.pub.textContent = ''; return; }
  facts.size.textContent = many(now.bytes.length, 'byte') + ' of program'; facts.time.textContent = ms(Math.max(now.took, 0.01)) + ' for ' + many(size(), 'pixel');
  facts.check.className = now.check ? (now.check[1] ? 'off' : 'checked') : ''; facts.check.textContent = !now.check ? '' : now.check[1] ? `${count(now.check[1])} of 1,024 inputs come out wrong` : 'all 1,024 possible inputs come out right';
  facts.check.title = 'A result depends on one byte (256 values) and which of the four it is. The page runs the program on all of them after every change, and compares with plain arithmetic.';
  facts.pub.textContent = now.published ? 'This is the published program, byte for byte.' : same(S.p, fresh()) ? 'This is a first draft. Something is wrong with its clouds; the third chapter finds out what.' : 'This is your version. What was measured on real chips is the published one.';
}
/** Someone's own photo, on this page only: 960 wide, and cut to a shape between 2:1 and 4:5. */
async function own(blob) {
  let img; try { img = await createImageBitmap(blob); } catch { cap.textContent = 'This browser can’t open that file as a picture.'; return; }
  const H = 2 * Math.round(clamp(960 * img.height / img.width, 480, 1200) / 2), k = Math.max(960 / img.width, H / img.height), c = document.createElement('canvas'); c.width = 960; c.height = H;
  const x = c.getContext('2d', { willReadFrequently: true }); x.imageSmoothingQuality = 'high'; x.fillStyle = '#fff'; x.fillRect(0, 0, 960, H); x.drawImage(img, (960 - k * img.width) / 2, (H - k * img.height) / 2, k * img.width, k * img.height);
  photo = { W: 960, H, px: x.getImageData(0, 0, 960, H).data, own: true }; newPhoto(); ask();
}
document.addEventListener('dragover', (ev) => ev.preventDefault());
document.addEventListener('drop', (ev) => { ev.preventDefault(); const f = [...ev.dataTransfer.files].find((q) => q.type.startsWith('image/')); if (f) own(f); });

// ---------------------------------------------------------------------------------------------------- a line, in words
const tip = $('#tip');
function say(e, x, y) {
  const l = e && e.dataset.line, words = l && C.MC.say(e.dataset.isa, l.replace(/\s+/g, ' '));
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
    ev.preventDefault(); off(); const all = [...root.querySelectorAll('.l[data-line]')].filter((e) => e.checkVisibility()), e = all[i = clamp(i + by[1], 0, all.length - 1)];
    e.classList.add('read'); e.scrollIntoView({ block: 'nearest' }); beside(e);
  });
  root.addEventListener('blur', off);
  return root;
}

// ---------------------------------------------------------------------------------------------------- where we are
let shown = 0, show = () => {};
WIDE.addEventListener('change', () => { shown = 0; ask(); });
$('#nav').append(...CHAPTERS.map((c, i) => h('a', { href: '#' + (i + 1) }, h('b', null, i + 1), c.nav)));
function open() {
  const c = CHAPTERS[S.ch - 1], root = $('#lesson'), next = CHAPTERS[S.ch], back = CHAPTERS[S.ch - 2]; shown = S.ch; S.show = S.hot = null; S.play = false; tip.hidden = true;
  if ($('#whole')) $('#whole').remove(); $('#aside').textContent = '';
  const [nodes, f] = c.make(); show = f;
  root.replaceChildren(h('h1', { tabindex: -1 }, c.title), ...nodes, h('div.next', null, back ? h('a.back', { href: '#' + (S.ch - 1) }, '← ' + back.nav) : h('span'), next ? h('a.btn.go', { href: '#' + (S.ch + 1) }, next.title + ' →') : h('span')));
  [...$('#nav').children].forEach((a, i) => { if (i + 1 === S.ch) { a.setAttribute('aria-current', 'step'); a.scrollIntoView({ block: 'nearest', inline: 'center' }); } else a.removeAttribute('aria-current'); });
  document.title = c.title + ' · dusk'; scrollTo(0, 0);
}
/** The address keeps the chapter and the program, so a link shows someone else what you see. */
const address = () => { const d = C.DRAFT, q = S.p, s = [S.ch, ...(same(q.light, d.light) ? [] : ['light=' + q.light]), ...(same(q.tint, d.tint) ? [] : ['tint=' + q.tint]), ...(q.stop ? [] : ['stop=out']), ...(q.off.length ? ['out=' + q.off.map((x) => x.slice(2))] : []), ...(q.step === 4 ? [] : ['step=' + q.step])]; return '#' + s.join('&'); };
let wrote = null, later = 0;                                      // the address as this page last wrote or read it: anything else there is a link, Back, or typing
function read() {
  const first = wrote === null, [ch, ...rest] = decodeURIComponent(location.hash.slice(1)).split('&'), q = Object.fromEntries(rest.map((x) => x.split('=')));
  S.ch = clamp(parseInt(ch, 10) || 1, 1, CHAPTERS.length); wrote = location.hash;
  if (rest.length && (first || !(history.state && history.state.own))) {      // Back changes the chapter and leaves the program as it is
    const three = (s, d, top) => { const v = (s || '').split(',').map(Number); return v.length === 3 && v.every(Number.isFinite) ? v.map((x) => clamp(x, 0, top)) : [...d]; }, d = C.DRAFT;
    S.p = { light: three(q.light, d.light, 4), tint: three(q.tint, d.tint, 2), stop: q.stop !== 'out', off: ['light', 'tint'].filter((x) => (q.out || '').split(',').includes(x)).map((x) => '× ' + x), step: clamp(parseInt(q.step, 10) || 4, 1, 64) };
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
  if (stale) { stale = false; build(); }
  if (shown !== S.ch) open();
  if (S.play) { S.turn = Math.min(1, S.turn + Math.min(50, t - last) / 9000); if (S.turn >= 1) S.play = false; }     // nine seconds from top to bottom
  last = t;
  stage(); show(); tell();
  if (address() !== wrote) write();
  if (S.play) ask();
}
newPhoto(); ask();
