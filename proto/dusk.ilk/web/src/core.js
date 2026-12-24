// dusk's page without the page: the program as data, its edits, one pixel's walk through it, and the files it leaves as. No DOM, so
// web/test.js runs all of it in Node, and ref/m1.py runs what `anec` makes on a real neural chip.
//
// The lines come from the package's own listings (build.py copies them into DATA). In dusk's listings every note names a step, and
// the same step has the same note in each, which is how the page puts the chips side by side. An edit changes a line's text; the
// module is assembled from the text by ilk-mc.js, so what the page shows is what runs.
'use strict';
const MC = typeof module !== 'undefined' ? require('../../../../ilk/mc/ilk-mc.js') : customElements.get('ilk-mc').api;
const WASM = MC.compile(MC.TABLES.wasm);

// ---------------------------------------------------------------------------------------------------- the program
const PUBLISHED = { light: [1.6, 1.6, 1.6], tint: [0.8, 0.49, 0.45], stop: false, off: [], step: 4 };
const DRAFT = { ...PUBLISHED, stop: true };                      // where the page starts: one line too many
const STOP = { name: 'stop at 255', lines: ['        v128.const f32x4 255.0 255.0 255.0 255.0', '        f32x4.min'] };

/** A listing's body -> [{name, lines}]: a step begins at a note; the lines before the first note have the name ''. */
function steps(body) {
  const out = [{ name: '', lines: [] }];
  for (const s of body.split('\n')) {
    const m = /^\s*<ilk-note>(.*)<\/ilk-note>$/.exec(s);
    if (m) out.push({ name: m[1], lines: [] }); else if (s) out[out.length - 1].lines.push(s);
  }
  return out;
}

/** The two steps that make the look, as the listings' notes name them. */
const LIGHT = 'multiply by the light', TINT = 'multiply by the tint';

/** A number as the listing writes it: the shortest text that is the same 32-bit float. */
const num = (x) => { const s = String(+Math.fround(x).toPrecision(7)); return /[.e]/.test(s) ? s : s + '.0'; };

/** The WebAssembly program with these numbers: its steps, in order, with the lines that run. `off` names steps taken out, `stop`
 *  puts the extra stop in, and `step` is how many bytes the loop moves on. */
function wasmSteps(data, p) {
  const out = [];
  for (const s of steps(data.wasm)) {
    if (p.off.includes(s.name)) continue;
    const k = { [LIGHT]: p.light, [TINT]: p.tint }[s.name];
    out.push({ ...s, lines: s.lines.map((l) => (k ? l.replace(/f32x4 .*$/, `f32x4 ${k.map(num).join(' ')} 1.0`) : s.name === 'next pixel' ? l.replace(/i32\.const 4$/, 'i32.const ' + p.step) : l)) });
    if (p.stop && (s.name === LIGHT || (p.off.includes(LIGHT) && s.name === 'make room above 255'))) out.push(STOP);
  }
  if (p.stop && !out.includes(STOP)) out.splice(out.findIndex((s) => s.name === 'make room above 255') + 1, 0, STOP);
  return out;
}

/** The same program with one colour at a time (src/one.ilk.wasm.htm), with these numbers and these steps. */
function oneSteps(data, p) {
  const out = [];
  for (const s of steps(data.one)) {
    const [, colour, name] = /^(red|green|blue)(?::)? (.*)$/.exec(s.name) || [], c = ['red', 'green', 'blue'].indexOf(colour), k = { [LIGHT]: p.light, [TINT]: p.tint }[name];
    if (!p.off.includes(name)) out.push({ ...s, lines: s.lines.map((l) => (k ? l.replace(/f32\.const .*$/, 'f32.const ' + num(k[c])) : s.name === 'next pixel' ? l.replace(/i32\.const 4$/, 'i32.const ' + p.step) : l)) });
    if (p.stop && name === LIGHT) out.push({ name: colour + ': ' + STOP.name, lines: ['        f32.const 255.0', '        f32.min'] });
  }
  return out;
}

/** Lines -> the module's bytes, and each line's own bytes. A line the table refuses throws. */
function assemble(lines) {
  const m = MC.analyzeWasm([{ t: 'text', s: lines.join('\n') }], WASM), bad = m.rows.find((r) => r.err);
  if (bad) throw new Error(bad.s.trim() + ': ' + bad.err);
  return { bytes: MC.assembleWasm(m.rows, WASM), rows: m.rows };
}

/** What the steps say a byte becomes, in plain arithmetic with 32-bit floats: the check of an edited program. */
function says(p, byte, c) {
  const r = Math.fround, on = (s) => !p.off.includes(s);
  let v = byte;
  if (on(LIGHT)) v = r(v * r(c < 3 ? p.light[c] : 1));
  if (p.stop) v = Math.min(v, 255);
  if (on(TINT)) v = r(v * r(c < 3 ? p.tint[c] : 1));
  const f = Math.floor(v), d = v - f;
  return Math.min(d > 0.5 || (d === 0.5 && f % 2) ? f + 1 : f, 255);
}

/** A WebAssembly memory with the picture from `BASE` on, and scratch room below it. */
const BASE = 65536;
class Machine {
  constructor() { this.memory = new WebAssembly.Memory({ initial: 2 }); }
  /** Make room for n pixels. */
  room(n) { const have = this.memory.buffer.byteLength, want = BASE + 4 * n; if (want > have) this.memory.grow(Math.ceil((want - have) / 65536)); }
  get bytes() { return new Uint8Array(this.memory.buffer); }
  /** Module bytes -> dusk(at, end). */
  load(bytes) { return new WebAssembly.Instance(new WebAssembly.Module(bytes), { page: { memory: this.memory } }).exports.dusk; }
  /** Every value of every byte, through the program: [how many inputs, how many answers differ from `says`]. */
  check(run, p) {
    const b = this.bytes;
    for (let i = 0; i < 1024; i++) b[i] = i >> 2;
    run(0, 1024);
    let wrong = 0;
    for (let i = 0; i < 1024; i++) wrong += b[i] !== says(p, i >> 2, i & 3);
    return [1024, wrong];
  }
}

// ---------------------------------------------------------------------------------------------------- one pixel's walk
// The same lines with a probe after each: copy what is on top of the pile, write the copy down, leave the pile as it was. The
// probe's own two boxes (3 and 4) go behind the listing's.
const plumbing = (s) => s.lines.some((l) => /^\s*(\(|br_if|b\.ne|cbz|ret)/.test(l)); // a step that moves the program along and doesn't touch the pixel
function probes(all) {
  const spots = [], lines = [];
  for (const s of all) {
    for (const l of s.lines) {
      const op = l.trim();
      lines.push(op === '(local v128)' ? '    (local v128 v128 i32)' : l);
      if (plumbing(s) || /^local\.|^i32\.store$/.test(op)) continue;
      const wide = !op.includes('extract_lane'), at = 4096 + 16 * spots.length, t = wide ? 3 : 4;
      lines.push(`        local.tee ${t}`, `        i32.const ${at}`, `        local.get ${t}`, wide ? '        v128.store' : '        i32.store');
      spots.push({ step: s.name, line: op, at });
    }
  }
  return { lines, spots };
}
/** The four numbers a line left on the pile, read as the kind of number the line makes. */
function top(buffer, { line, at }) {
  const T = /^(v128\.load|i32x4\.extract|i8x16)/.test(line) ? Uint8Array : /^i16x8/.test(line) ? Int16Array : /^(f32x4|v128\.const)/.test(line) ? Float32Array : Int32Array;
  return [...new T(buffer, at, 4)];
}
/** The program, ready to be walked through by one pixel (four bytes) after another: each gives [{step, line, four}], and the four bytes that come out. */
function walker(machine, all) {
  const { lines, spots } = probes(all), run = machine.load(assemble(lines).bytes);
  return (pixel) => { machine.bytes.set(pixel, 0); run(0, 4); return { trail: spots.map((s) => ({ ...s, four: top(machine.memory.buffer, s) })), out: [...machine.bytes.slice(0, 4)] }; };
}
const walk = (machine, all, pixel) => walker(machine, all)(pixel);

// ---------------------------------------------------------------------------------------------------- the Arm program
/** The Arm listing with these numbers in its data lines. A step that was taken out multiplies by 1; the draft's extra stop is not in it. */
function armSteps(data, p) {
  const kept = (name, k) => (p.off.includes(name) ? [1, 1, 1] : k);
  return steps(data.a64).map((s) => {
    const k = { light: kept(LIGHT, p.light), tint: kept(TINT, p.tint) }[s.name];
    let i = 0;
    return k ? { ...s, lines: s.lines.map((l) => (/^\.float/.test(l) ? `.float ${[...k, 1].map((x) => String(+Math.fround(x).toPrecision(7)))[i++]}` : l)) } : s;
  });
}
/** Run the Arm lines here, one at a time, on one pixel: this page's own reading of the 14 instructions the listing uses. Yields
    {n, line, x: [x0, x1, x2], v: [v0, v1, v2], wrote} after each line. ref/results and `ilk check` say what a real chip does. */
function* arm(all, pixel, count) {
  const lines = all.flatMap((s) => s.lines), code = [], at = {}, floats = [];
  for (const l of lines) if (/^L\d+:$/.test(l)) at[l.slice(0, -1)] = code.length; else { code.push(l); floats.push(/^\.float/.test(l) ? Number(l.slice(7)) : 0); }
  const x = [0, count, 0], v = [0, 1, 2].map(() => new DataView(new ArrayBuffer(16))), mem = Uint8Array.from(pixel);
  const lane = (d, k, i) => ({ f: () => d.getFloat32(4 * i, true), s: () => d.getInt32(4 * i, true), h: () => d.getInt16(2 * i, true), uh: () => d.getUint16(2 * i, true), b: () => d.getUint8(i) })[k]();
  const fill = (d, k, xs) => { const n = new DataView(new ArrayBuffer(16)); xs.forEach((q, i) => ({ f: () => n.setFloat32(4 * i, q, true), s: () => n.setInt32(4 * i, q, true), h: () => n.setInt16(2 * i, q, true), b: () => n.setUint8(i, q) })[k]()); v[d] = n; };
  const even = (q) => { const f = Math.floor(q), d = q - f; return d > 0.5 || (d === 0.5 && f % 2) ? f + 1 : f; }, I4 = [0, 1, 2, 3], hold = (q, lo, hi) => Math.min(hi, Math.max(lo, q));
  let zero = false, wrote = null, shape = 'f';                      // shape: the kind of number the last line that filled v0 left there
  for (let pc = 0, go = 0; pc < code.length && go < 1000; go++) {
    const l = code[pc], n = pc, op = l.split(' ')[0], r = [...l.matchAll(/\b[xvs](\d+)/g)].map((m) => +m[1]), to = at[(/L\d+/.exec(l) || [])[0]];
    pc++;
    if (op === 'cbz') { if (x[r[0]] === 0) pc = to; }
    else if (op === 'adr') x[r[0]] = to;
    else if (op === 'ld1') [r[0], r[1]].forEach((d, i) => fill(d, 'f', I4.map((q) => floats[x[r[2]] + 4 * i + q])));
    else if (op === 'ldr') fill(r[0], 'b', [...mem.slice(x[r[1]] % 4, x[r[1]] % 4 + 4)]);
    else if (op === 'uxtl') { const wide = l.includes('.4s'), d = v[r[1]]; fill(r[0], wide ? 's' : 'h', (wide ? I4 : [...I4, 4, 5, 6, 7]).map((i) => lane(d, wide ? 'uh' : 'b', i))); }
    else if (op === 'ucvtf') { const d = v[r[1]]; fill(r[0], 'f', I4.map((i) => lane(d, 's', i) >>> 0)); }
    else if (op === 'fmul') { const a = v[r[1]], b = v[r[2]]; fill(r[0], 'f', I4.map((i) => Math.fround(lane(a, 'f', i) * lane(b, 'f', i)))); }
    else if (op === 'frintn') { const d = v[r[1]]; fill(r[0], 'f', I4.map((i) => even(lane(d, 'f', i)))); }
    else if (op === 'fcvtzs') { const d = v[r[1]]; fill(r[0], 's', I4.map((i) => hold(Math.trunc(lane(d, 'f', i)), -(2 ** 31), 2 ** 31 - 1))); }
    else if (op === 'sqxtun') { const d = v[r[1]]; fill(r[0], 'h', I4.map((i) => hold(lane(d, 's', i), 0, 65535))); }
    else if (op === 'uqxtn') { const d = v[r[1]]; fill(r[0], 'b', [...I4, 4, 5, 6, 7].map((i) => Math.min(255, lane(d, 'uh', i)))); }
    else if (op === 'str') { wrote = I4.map((i) => lane(v[r[0]], 'b', i)); x[r[1]] += 4; }
    else if (op === 'subs') { x[r[0]] = x[r[1]] - 1; zero = x[r[0]] === 0; }
    else if (op === 'b.ne') { if (!zero) pc = to; }
    else if (op !== 'ret') throw new Error('no reading for ' + l);
    shape = { ldr: 'b', uxtl: l.includes('.4s') ? 's' : 'uh', ucvtf: 'f', fmul: 'f', frintn: 'f', fcvtzs: 's', sqxtun: 'uh', uqxtn: 'b' }[op] || shape;
    yield { n, line: l, x: [...x], v: v.map((d, i) => I4.map((k) => lane(d, i ? 'f' : shape, k))), wrote };
    if (op === 'ret') return;
  }
}

/** What each Arm line is for, in this program. (ilk/mc/say.toml has the words for any program: `v0 = v0 × v1, four at once`.) */
const JOB = {
  'cbz x1, L2': 'no pixels? then go to L2, the end',
  'adr x2, L3': 'x2 points to the stored numbers, at L3',
  'ld1 {v1.4s-v2.4s}, [x2]': 'fetch them: the light into v1, the tint into v2',
  'ldr s0, [x0]': 'pick up the four bytes of one pixel',
  'uxtl v0.8h, v0.8b': 'make room: two bytes for each number',
  'uxtl v0.4s, v0.4h': 'more room: four bytes for each',
  'ucvtf v0.4s, v0.4s': 'allow a decimal point',
  'fmul v0.4s, v0.4s, v1.4s': 'multiply the pixel by the light',
  'fmul v0.4s, v0.4s, v2.4s': 'multiply the pixel by the tint',
  'frintn v0.4s, v0.4s': 'round',
  'fcvtzs v0.4s, v0.4s': 'write them as whole numbers again',
  'sqxtun v0.4h, v0.4s': 'pack: two bytes for each number',
  'uqxtn v0.8b, v0.8h': 'pack again: one byte each, and stop at 255',
  'str s0, [x0], #4': 'put the pixel back, and move on to the next',
  'subs x1, x1, #1': 'one pixel less to do',
  'b.ne L1': 'pixels left? back to L1',
  ret: 'done: back to whoever started the program',
};

// ---------------------------------------------------------------------------------------------------- the graphics chip
const vec = (k) => `vec4(${k.map(num).join(', ')}, 1.0)`;
/** The page's GPU program with these numbers. It rounds by itself, twice: a chip may be off by a hair when it reads a colour, and may round its
 *  own way when it writes one. (A GTX 1080 turns over at 0.544, not at a half: without these two, 14 of the 1,024 answers came out one too low.) */
function frag(data, p) {
  const line = { [LIGHT]: `  px *= ${vec(p.light)};`, [TINT]: `  px *= ${vec(p.tint)};` };
  let n = 0;
  return data.frag.replace(/^ {2}px \*= .*$/gm, () => [p.off.includes(LIGHT) ? '' : line[LIGHT] + (p.stop ? '\n  px = min(px, 255.0);' : ''), p.off.includes(TINT) ? '' : line[TINT]][n++]);
}

/** The chip's own name in what a browser calls it: 'ANGLE (Apple, ANGLE Metal Renderer: Apple M1, Unspecified Version)' -> 'Apple M1'. Under Linux an
 *  Apple chip goes by its part number, and G13 is the graphics half of an M1, G14 of an M2. */
function chipName(s) {
  const [, name, unsure] = /^(.*?)(, or similar)?$/.exec(s), all = /^ANGLE \((.*)\)(?: on .*)?$/.exec(name), parts = (all ? all[1] : name).split(/, (?![^(]*\))/);
  return (all && parts[1] || parts[0]).replace(/^ANGLE Metal Renderer: /, '').replace(/^Vulkan [\d.]+ \((.*)\)$/, '$1').replace(/ \(0x[0-9A-Fa-f]+\)| Direct3D.*$|\/PCIe.*$|\((R|TM)\)/g, '').replace(/^(\w+) \1 /, '$1 ').replace(/^AGX G(\d\d).*/, (_, g) => 'Apple M' + (g - 12)).replace(/^(Apple M\d[^(]*) \(.*/, '$1').replace(/ {2,}/g, ' ').trim() + (unsure || '');
}

// ---------------------------------------------------------------------------------------------------- the neural chip
const DOTS = 512, ACROSS = 32, DOWN = 16;
/** A number as 16 bits (IEEE half, to nearest, ties to even), and back. */
const halfBuf = new DataView(new ArrayBuffer(8));
function half(x) {
  halfBuf.setFloat64(0, x);
  const s = halfBuf.getUint16(0) >> 15 << 15, a = Math.abs(x);
  if (a >= 65520) return s | 0x7c00;
  const e = Math.max(-14, Math.floor(Math.log2(a || 1e-30))), u = 2 ** (e - 10);
  let m = a / u; const f = Math.floor(m), d = m - f; m = d > 0.5 || (d === 0.5 && f % 2) ? f + 1 : f;
  return s | (m >= 1024 ? ((e + 14) << 10) + m : m);
}
const unhalf = (h) => { const e = h >> 10 & 31, m = h & 1023, v = e ? (1 + m / 1024) * 2 ** (e - 15) : m * 2 ** -24; return h >> 15 ? -v : v; };

/** A pattern around a dot is a grid of 7 × 7 cells: the dot itself is the middle cell, and a cell says how much it takes from the old dot there. */
const REACH = 3, SIDE = 2 * REACH + 1, painted = (cells) => (dx, dy) => (Math.abs(dx) <= REACH && Math.abs(dy) <= REACH ? cells[(dy + REACH) * SIDE + dx + REACH] : 0);
const cells = (f) => Array.from({ length: SIDE * SIDE }, (_, i) => +f(i % SIDE - REACH, Math.floor(i / SIDE) - REACH).toFixed(2));
/** The four recorded looks. What the page's grid shows is all there is to them, to the last decimal. */
const LOOKS = {
  keep: painted(cells((dx, dy) => (dx === 0 && dy === 0 ? 1 : 0))),
  mirror: null,                                                  // not a pattern around a dot: each takes from the one across
  blur: painted(cells((dx, dy) => Math.exp(-(dx * dx + dy * dy) / 2.6))),
  smear: painted(cells((dx, dy) => (dy === 0 ? 0.82 ** Math.abs(dx) : 0))),
};
/** A pattern around a dot -> the table, one row of 512 numbers a dot (16-bit numbers). Each row is scaled to add up to 1, so the picture stays as bright; one that
 *  takes away more than it adds is scaled to -1, so that a number below 0 always takes light away. */
function table(look) {
  const w = new Float64Array(DOTS * DOTS), W = 2 * ACROSS - 1, near = new Float64Array(W * (2 * DOWN - 1));     // near: the pattern, asked once for each distance
  if (look) for (let dy = 1 - DOWN; dy < DOWN; dy++) for (let dx = 1 - ACROSS; dx < ACROSS; dx++) near[(dy + DOWN - 1) * W + dx + ACROSS - 1] = look(dx, dy);
  for (let i = 0; i < DOTS; i++) {
    const X = i % ACROSS, Y = i / ACROSS | 0;
    if (look === null) { w[i * DOTS + Y * ACROSS + ACROSS - 1 - X] = 1; continue; }
    let sum = 0;
    for (let y = 0, j = 0; y < DOWN; y++) for (let x = 0, at = (y - Y + DOWN - 1) * W - X + ACROSS - 1; x < ACROSS; x++, j++) sum += w[i * DOTS + j] = near[at + x];
    const by = Math.abs(sum) < 0.25 ? 1 : Math.abs(sum);           // a pattern that cancels out finds edges; it has no brightness to keep
    for (let j = 0; j < DOTS; j++) if (w[i * DOTS + j]) w[i * DOTS + j] = unhalf(half(w[i * DOTS + j] / by));
  }
  return w;
}
/** One colour through the table, by the law: strength × the sum. */
function through(w, x, strength) {
  const y = new Float64Array(DOTS);
  for (let i = 0; i < DOTS; i++) { let s = 0; for (let j = 0; j < DOTS; j++) if (w[i * DOTS + j]) s += w[i * DOTS + j] * x[j]; y[i] = strength * s; }
  return y;
}
/** The program file an M1's neural chip runs: the form (the same for every look), the strength, and the table after it. */
function anec(form, w, strength) {
  const out = new Uint8Array(4736 + 2 * DOTS * DOTS), dv = new DataView(out.buffer);
  for (const l of form.split('\n')) if (/^[0-9a-f]{4} /.test(l)) l.slice(5).trim().split(/\s+/).forEach((h, i) => dv.setUint32(parseInt(l, 16) + 4 * i, parseInt(h, 16), true));
  dv.setUint16(0x1250, half(strength), true);
  for (let i = 0; i < DOTS; i++) for (let j = 0; j < DOTS; j++) if (w[i * DOTS + j]) dv.setUint16(0x1280 + 2 * ((i / 32 | 0) * 16384 + j * 32 + i % 32), half(w[i * DOTS + j]), true);
  return out;
}
/** The photo as 32 × 16 dots of three colours: averages over the middle of the picture. */
function dots(px, W, H) {
  const c = W / ACROSS, top = (H - c * DOWN) / 2, out = new Uint8Array(DOTS * 3);
  for (let i = 0; i < DOTS; i++) for (let k = 0; k < 3; k++) {
    let s = 0;
    for (let y = 0; y < c; y++) for (let x = 0; x < c; x++) s += px[4 * ((top + (i / ACROSS | 0) * c + y) * W + (i % ACROSS) * c + x) + k];
    out[3 * i + k] = Math.round(s / (c * c));
  }
  return out;
}

// ---------------------------------------------------------------------------------------------------- what leaves the page
const b64 = (bytes) => { let s = ''; for (const x of bytes) s += String.fromCharCode(x); return btoa(s); };
/** The program in a web page: paste, and call dusk(imageData). */
const snippet = (bytes) => `// ${bytes.length} bytes of machine code. dusk(imageData) changes the pixels in place.
const code = Uint8Array.from(atob("${b64(bytes).replace(/(.{100})(?=.)/g, '$1" +\n  "')}"), (c) => c.charCodeAt(0));
const memory = new WebAssembly.Memory({ initial: 1 });
const { exports } = new WebAssembly.Instance(new WebAssembly.Module(code), { page: { memory } });
function dusk(image) {
  const short = image.data.length - memory.buffer.byteLength;
  if (short > 0) memory.grow(Math.ceil(short / 65536));
  const pixels = new Uint8Array(memory.buffer, 0, image.data.length);
  pixels.set(image.data);
  exports.dusk(0, pixels.length);
  image.data.set(pixels);
  return image;
}
`;
/** The program as a filter that CSS can put on a picture or a video. One matrix does light and tint in one go. With the early stop in, it takes two, because a filter
 *  stops at 255 after each step, as a layer does. */
function filter(p) {
  const kept = (s, k) => (p.off.includes(s) ? [1, 1, 1] : k), light = kept(LIGHT, p.light), tint = kept(TINT, p.tint), steps = p.stop ? [light, tint] : [light.map((x, c) => x * tint[c])];
  return `<!-- Once, anywhere in the page: -->
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <filter id="dusk" color-interpolation-filters="sRGB">
${steps.map((k) => `    <feColorMatrix values="${[...k, 1].map((x, c) => [0, 1, 2, 3, 4].map((i) => (i === c ? +x.toFixed(6) : 0)).join(' ')).join('\n' + ' '.repeat(27))}"/>`).join('\n')}
  </filter>
</svg>
<!-- Then, on any picture or video: style="filter: url(#dusk)" -->
`;
}
/** A listing with these steps, as a file ilk reads: `ilk fmt` completes its header. */
const listing = (all) => '<ilk-mc>\n' + all.flatMap((s) => [...(s.name ? [`<ilk-note>${s.name}</ilk-note>`] : []), ...s.lines]).join('\n') + '\n</ilk-mc>\n';

const Core = { MC, PUBLISHED, DRAFT, STOP, LIGHT, TINT, BASE, DOTS, ACROSS, DOWN, LOOKS, REACH, SIDE, painted, cells, JOB, plumbing, Machine, steps, num, wasmSteps, oneSteps, assemble, says, probes, walker, walk, armSteps, arm, frag, chipName, half, unhalf, table, through, anec, dots, snippet, filter, listing };
if (typeof module !== 'undefined') module.exports = Core;
