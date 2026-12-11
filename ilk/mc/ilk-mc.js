/* ilk-mc.js: the viewer for machine-code listings (<col>.ilk.<isa>.htm). Design: proto/notes/ilk-mc-listing-design.md.
 *
 * One plain classic script: no build step, no dependencies, no fetch. Classic, because browsers refuse module
 * scripts on file://. A listing loads it with `<script defer src="…/ilk/mc/ilk-mc.js">`. It defines <ilk-mc>, which
 * replaces the plain text body with a coloured, clickable view. Without it the listing stays readable static HTML.
 *
 * What it adds:
 *  - colour by instruction class (the table's `class`), with a legend whose chips focus one class;
 *  - labels and branches you can click (a branch jumps to its label, a label lights up what branches to it);
 *  - hover on a line: offset, the raw word in hex, and the conventional Arm spelling (computed from the table);
 *  - notes and annotations inline;
 *  - a toggle between one-letter registers (`g`) and the usual form (`x6`), and an offset/hex gutter.
 *
 * The encoding table below is a generated copy of ilk/mc/a64.toml: regenerate it with `python3 ilk/mc/mkjs.py`,
 * and `python3 ilk/mc/mkjs.py --check` (run by ilk/mc/test_mc.py) fails when the two differ. File:// can't fetch
 * the TOML, which is why the copy exists. Everything else here is table interpretation: nothing per instruction.
 */
(function (root) {
  'use strict';

  /* ilk-mc:table:begin (generated from a64.toml by ilk/mc/mkjs.py; do not edit by hand) */
const TABLES = {"a64":{"ops":[{"name":"add.e","op":"add.e","pat":"10001011001 mmmmm ooo iii nnnnn ddddd","f":"d:XS n:XS m:X o:U i:U","class":"alu","asm":"add {d}, {n}, {m}, {o:ext} #{i}"},{"name":"sub.e","op":"sub.e","pat":"11001011001 mmmmm ooo iii nnnnn ddddd","f":"d:XS n:XS m:X o:U i:U","class":"alu","asm":"sub {d}, {n}, {m}, {o:ext} #{i}"},{"name":"add.r","op":"add","pat":"10001011 hh 0 mmmmm iiiiii nnnnn ddddd","f":"d:X n:X m:X h:U i:U","class":"alu","asm":"add {d}, {n}, {m}, {h:shift} #{i}"},{"name":"subs.r","op":"subs","pat":"11101011 hh 0 mmmmm iiiiii nnnnn ddddd","f":"d:X n:X m:X h:U i:U","class":"alu","asm":"subs {d}, {n}, {m}, {h:shift} #{i}","alias":["d=31 h=0 i=0 => cmp {n}, {m}","d=31 => cmp {n}, {m}, {h:shift} #{i}"]},{"name":"orr.r","op":"orr","pat":"10101010 hh 0 mmmmm iiiiii nnnnn ddddd","f":"d:X n:X m:X h:U i:U","class":"logic","asm":"orr {d}, {n}, {m}, {h:shift} #{i}","alias":["n=31 h=0 i=0 => mov {d}, {m}"]},{"name":"add.i","op":"add.i","pat":"100100010 h iiiiiiiiiiii nnnnn ddddd","f":"d:XS n:XS i:U h:U","class":"alu","asm":"add {d}, {n}, #{i}{h:sh12}","alias":["i=0 h=0 n=31 => mov {d}, {n}","i=0 h=0 d=31 => mov {d}, {n}"]},{"name":"subs.i","op":"subs.i","pat":"111100010 h iiiiiiiiiiii nnnnn ddddd","f":"d:X n:XS i:U h:U","class":"alu","asm":"subs {d}, {n}, #{i}{h:sh12}","alias":["d=31 => cmp {n}, #{i}{h:sh12}"]},{"name":"subs.iw","op":"subs.iw","pat":"011100010 h iiiiiiiiiiii nnnnn ddddd","f":"d:W n:WS i:U h:U","class":"alu","asm":"subs {d}, {n}, #{i}{h:sh12}","alias":["d=31 => cmp {n}, #{i}{h:sh12}"]},{"name":"and.i","op":"and.i","pat":"100100100 N rrrrrr kkkkkk nnnnn ddddd","f":"d:XS n:X N:U r:U k:U","class":"logic","asm":"and {d}, {n}, #{N:bm}"},{"name":"ubfm","op":"ubfm","pat":"1101001101 rrrrrr kkkkkk nnnnn ddddd","f":"d:X n:X r:U k:U","class":"logic","asm":"ubfm {d}, {n}, #{r}, #{k}","alias":["k!=63 r=@k+1 => lsl {d}, {n}, #{k:sub63}"]},{"name":"movz","op":"movz","pat":"110100101 hh iiiiiiiiiiiiiiii ddddd","f":"d:X i:U h:U","class":"move","asm":"movz {d}, #{i}{h:sh16}","alias":["=> mov {d}, #{i:movimm}"]},{"name":"movz.w","op":"movz.w","pat":"0101001010 h iiiiiiiiiiiiiiii ddddd","f":"d:W i:U h:U","class":"move","asm":"movz {d}, #{i}{h:sh16}","alias":["=> mov {d}, #{i:movimm}"]},{"name":"movn.w","op":"movn.w","pat":"0001001010 h iiiiiiiiiiiiiiii ddddd","f":"d:W i:U h:U","class":"move","asm":"movn {d}, #{i}{h:sh16}","alias":["=> mov {d}, #{i:movnimm}"]},{"name":"movk.w","op":"movk.w","pat":"0111001010 h iiiiiiiiiiiiiiii ddddd","f":"d:W i:U h:U","class":"move","asm":"movk {d}, #{i}{h:sh16}"},{"name":"madd","op":"madd","pat":"10011011000 mmmmm 0 aaaaa nnnnn ddddd","f":"d:X n:X m:X a:X","class":"alu","asm":"madd {d}, {n}, {m}, {a}","alias":["a=31 => mul {d}, {n}, {m}"]},{"name":"csinv.w","op":"csinv.w","pat":"01011010100 mmmmm cccc 00 nnnnn ddddd","f":"d:W n:W m:W c:C","class":"alu","asm":"csinv {d}, {n}, {m}, {c}","alias":["n=31 m=31 => csetm {d}, {c:inv}"]},{"name":"adr","op":"adr","pat":"0 ll 10000 iiiiiiiiiiiiiiiiiii ddddd","f":"d:X A:ADR","class":"move","asm":"adr {d}, {A:tgt}"},{"name":"b","op":"b","pat":"000101 iiiiiiiiiiiiiiiiiiiiiiiiii","f":"i:B26","class":"branch","asm":"b {i:tgt}"},{"name":"b.c","op":"b.c","pat":"01010100 iiiiiiiiiiiiiiiiiii 0 cccc","f":"c:C i:B19","class":"branch","asm":"b.{c} {i:tgt}"},{"name":"cbz","op":"cbz","pat":"10110100 iiiiiiiiiiiiiiiiiii ttttt","f":"t:X i:B19","class":"branch","asm":"cbz {t}, {i:tgt}"},{"name":"ret","op":"ret","pat":"1101011001011111000000 nnnnn 00000","f":"n:X","class":"branch","asm":"ret {n}"},{"name":"ldr.wr","op":"ldr.wr","pat":"10111000011 mmmmm ooo S 10 nnnnn ttttt","f":"t:W n:XS m:X o:U S:U","class":"mem","asm":"ldr {t}, [{n}, {m}, {o:ext} #{S:x2}]"},{"name":"str.wr","op":"str.wr","pat":"10111000001 mmmmm ooo S 10 nnnnn ttttt","f":"t:W n:XS m:X o:U S:U","class":"mem","asm":"str {t}, [{n}, {m}, {o:ext} #{S:x2}]"},{"name":"ldp.d+","op":"ldp.dp","pat":"0110110011 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","asm":"ldp {t}, {a}, [{n}], #{i:x8}"},{"name":"ldp.d","op":"ldp.d","pat":"0110110101 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","asm":"ldp {t}, {a}, [{n}, #{i:x8}]"},{"name":"stp.d","op":"stp.d","pat":"0110110100 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","asm":"stp {t}, {a}, [{n}, #{i:x8}]"},{"name":"stp.d!","op":"stp.dw","pat":"0110110110 iiiiiii aaaaa nnnnn ttttt","f":"t:D a:D n:XS i:S","class":"mem","asm":"stp {t}, {a}, [{n}, #{i:x8}]!"},{"name":"add.v","op":"add","pat":"0 q 001110 zz 1 mmmmm 100001 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","asm":"add {d}.{T}, {n}.{T}, {m}.{T}"},{"name":"sub.v","op":"sub","pat":"0 q 101110 zz 1 mmmmm 100001 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","asm":"sub {d}.{T}, {n}.{T}, {m}.{T}"},{"name":"cmeq.v","op":"cmeq","pat":"0 q 101110 zz 1 mmmmm 100011 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","asm":"cmeq {d}.{T}, {n}.{T}, {m}.{T}"},{"name":"cmge.v","op":"cmge","pat":"0 q 001110 zz 1 mmmmm 001111 nnnnn ddddd","f":"T:ARR d:V n:V m:V","class":"vint","asm":"cmge {d}.{T}, {n}.{T}, {m}.{T}"},{"name":"cmeq.0","op":"cmeq.z","pat":"0 q 001110 zz 100000100110 nnnnn ddddd","f":"T:ARR d:V n:V","class":"vint","asm":"cmeq {d}.{T}, {n}.{T}, #0"},{"name":"cmge.0","op":"cmge.z","pat":"0 q 101110 zz 100000100010 nnnnn ddddd","f":"T:ARR d:V n:V","class":"vint","asm":"cmge {d}.{T}, {n}.{T}, #0"},{"name":"abs.v","op":"abs","pat":"0 q 001110 zz 100000101110 nnnnn ddddd","f":"T:ARR d:V n:V","class":"vint","asm":"abs {d}.{T}, {n}.{T}"},{"name":"and.v","op":"and","pat":"0 q 001110001 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","asm":"and {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"},{"name":"bic.v","op":"bic","pat":"0 q 001110011 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","asm":"bic {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"},{"name":"orr.v","op":"orr","pat":"0 q 001110101 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","asm":"orr {d}.{q:b}, {n}.{q:b}, {m}.{q:b}","alias":["n=@m => mov {d}.{q:b}, {n}.{q:b}"]},{"name":"bit.v","op":"bit","pat":"0 q 101110101 mmmmm 000111 nnnnn ddddd","f":"q:QL d:V n:V m:V","class":"vint","asm":"bit {d}.{q:b}, {n}.{q:b}, {m}.{q:b}"},{"name":"shl.v","op":"shl","pat":"0 q 0011110 iiiiiii 010101 nnnnn ddddd","f":"q:Q d:V n:V i:U","class":"vint","asm":"shl {d}.{i:shT}, {n}.{i:shT}, #{i:shl}"},{"name":"dup.g","op":"dup","pat":"0 q 001110000 iiiii 000011 nnnnn ddddd","f":"q:Q d:V n:W i:U","class":"vmove","asm":"dup {d}.{i:dupT}, {n:wx}"},{"name":"dup.e","op":"dup.e","pat":"0 q 001110000 iiiii 000001 nnnnn ddddd","f":"q:Q d:V n:V i:U","class":"vmove","asm":"dup {d}.{i:dupT}, {n}.{i:el}[{i:idx}]"},{"name":"ins.g","op":"ins","pat":"01001110000 iiiii 000111 nnnnn ddddd","f":"d:V i:U n:W","class":"vmove","asm":"ins {d}.{i:el}[{i:idx}], {n:wx}","alias":["=> mov {d}.{i:el}[{i:idx}], {n:wx}"]},{"name":"movi.s","op":"movi","pat":"0 q 00111100000 iii 0 hh 0 01 iiiii ddddd","f":"q:Q d:V i:U h:U","class":"vmove","asm":"movi {d}.{q:s}, #{i}, lsl #{h:x8}"},{"name":"movi.b","op":"movi.b","pat":"0 q 00111100000 iii 1110 01 iiiii ddddd","f":"q:Q d:V i:U","class":"vmove","asm":"movi {d}.{q:b}, #{i}"},{"name":"fmov.v","op":"fmov","pat":"0 q 00111100000 iii 1111 01 iiiii ddddd","f":"q:Q d:V i:U","class":"vmove","asm":"fmov {d}.{q:s}, #{i:fp8}"},{"name":"fadd","op":"fadd","pat":"0 q 0011100 s 1 mmmmm 110101 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","asm":"fadd {d}.{T}, {n}.{T}, {m}.{T}"},{"name":"fsub","op":"fsub","pat":"0 q 0011101 s 1 mmmmm 110101 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","asm":"fsub {d}.{T}, {n}.{T}, {m}.{T}"},{"name":"fmul","op":"fmul","pat":"0 q 1011100 s 1 mmmmm 110111 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","asm":"fmul {d}.{T}, {n}.{T}, {m}.{T}"},{"name":"fdiv","op":"fdiv","pat":"0 q 1011100 s 1 mmmmm 111111 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","asm":"fdiv {d}.{T}, {n}.{T}, {m}.{T}"},{"name":"fmax","op":"fmax","pat":"0 q 0011100 s 1 mmmmm 111101 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","asm":"fmax {d}.{T}, {n}.{T}, {m}.{T}"},{"name":"fmla","op":"fmla","pat":"0 q 0011100 s 1 mmmmm 110011 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","asm":"fmla {d}.{T}, {n}.{T}, {m}.{T}"},{"name":"fmls","op":"fmls","pat":"0 q 0011101 s 1 mmmmm 110011 nnnnn ddddd","f":"T:FARR d:V n:V m:V","class":"vfp","asm":"fmls {d}.{T}, {n}.{T}, {m}.{T}"},{"name":"fabs","op":"fabs","pat":"0 q 0011101 s 100000111110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","asm":"fabs {d}.{T}, {n}.{T}"},{"name":"fcmlt.0","op":"fcmlt.z","pat":"0 q 0011101 s 100000111010 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","asm":"fcmlt {d}.{T}, {n}.{T}, #0.0"},{"name":"fcvtzs","op":"fcvtzs","pat":"0 q 0011101 s 100001101110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","asm":"fcvtzs {d}.{T}, {n}.{T}"},{"name":"frintn","op":"frintn","pat":"0 q 0011100 s 100001100010 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","asm":"frintn {d}.{T}, {n}.{T}"},{"name":"fsqrt","op":"fsqrt","pat":"0 q 1011101 s 100001111110 nnnnn ddddd","f":"T:FARR d:V n:V","class":"vfp","asm":"fsqrt {d}.{T}, {n}.{T}"},{"name":"fmla.e","op":"fmla.x","pat":"0 q 0011111 s L M mmmm 0001 H 0 nnnnn ddddd","f":"T:FARR d:V n:V M:VE","class":"vfp","asm":"fmla {d}.{T}, {n}.{T}, {M:ve}"},{"name":"fmul.e","op":"fmul.x","pat":"0 q 0011111 s L M mmmm 1001 H 0 nnnnn ddddd","f":"T:FARR d:V n:V M:VE","class":"vfp","asm":"fmul {d}.{T}, {n}.{T}, {M:ve}"},{"name":"ld1","op":"ld1","pat":"0 q 0011000100000 0 oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS","class":"vmem","asm":"ld1 {{t:list}}, [{n}]","where":"o=7,10,6,2"},{"name":"st1","op":"st1","pat":"0 q 0011000000000 0 oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS","class":"vmem","asm":"st1 {{t:list}}, [{n}]","where":"o=7,10,6,2"},{"name":"ld1+","op":"ld1.p","pat":"0 q 001100110 mmmmm oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS m:X","class":"vmem","asm":"ld1 {{t:list}}, [{n}], {m}","where":"o=7,10,6,2"},{"name":"st1+","op":"st1.p","pat":"0 q 001100100 mmmmm oooo zz nnnnn ttttt","f":"T:ARR o:U t:V n:XS m:X","class":"vmem","asm":"st1 {{t:list}}, [{n}], {m}","where":"o=7,10,6,2"},{"name":"ld1r+","op":"ld1r.p","pat":"0 q 001101110 mmmmm 110 0 zz nnnnn ttttt","f":"T:ARR t:V n:XS m:X","class":"vmem","asm":"ld1r {{t}.{T}}, [{n}], {m}"}]}};
/* ilk-mc:table:end */

  // ---------------------------------------------------------------------------------------------- kind semantics
  const LETTERS = 'abcdefghijklmnopqrstuvwxyzABCDEF';
  const COND = 'eq ne cs cc mi pl vs vc hi ls ge lt gt le al nv'.split(' ');
  const ARR = { '0,0': '8b', '1,0': '16b', '0,1': '4h', '1,1': '8h', '0,2': '2s', '1,2': '4s', '0,3': '1d', '1,3': '2d' };
  const FARR = { '0,0': '2s', '1,0': '4s', '1,1': '2d' };   // (q,sz); (0,1) is reserved and spells as q0s1
  const REGK = new Set(['X', 'XS', 'W', 'WS', 'V', 'D']);
  const SHAPEK = new Set(['ARR', 'FARR', 'Q', 'QL']);
  const BRK = new Set(['B26', 'B19', 'ADR']);
  const hex8 = (w) => (w >>> 0).toString(16).padStart(8, '0');
  const sgn = (n) => (n >= 0 ? '+' : '') + n;

  function parseAlias(a) {
    const i = a.indexOf('=> '), c = a.slice(0, i), asm = a.slice(i + 3);
    const conds = c.split(' ').filter(Boolean).map((t) => {
      const m = /^([A-Za-z])(!?=)(@?)([A-Za-z0-9]+)(?:\+([0-9]+))?$/.exec(t);
      if (!m) throw new Error('bad alias condition ' + t);
      return { l: m[1], ne: m[2] === '!=', ref: !!m[3], rhs: m[3] ? m[4] : Number(m[4]), plus: Number(m[5] || 0) };
    });
    return { conds, asm };
  }

  /** Table JSON -> ready-to-use entries: masks, field bit positions, shape spellings, op-name lookup. */
  function compile(T) {
    const ops = [], byName = new Map();
    for (const o of T.ops) {
      const bits = o.pat.replace(/ /g, '');
      if (bits.length !== 32) throw new Error('bad pattern for ' + o.name);
      let mask = 0, val = 0;
      const pos = {};
      for (let k = 0; k < 32; k++) {
        const b = 31 - k, ch = bits[k];
        if (ch === '0' || ch === '1') { mask = (mask | (1 << b)) >>> 0; if (ch === '1') val = (val | (1 << b)) >>> 0; }
        else (pos[ch] = pos[ch] || []).push(b);
      }
      const fields = o.f.split(' ').map((s) => { const [l, k] = s.split(':'); return { l, k }; });
      const shapeF = fields.find((f) => SHAPEK.has(f.k));
      const shapes = [];
      if (shapeF) {
        if (shapeF.k === 'ARR') for (const q of [0, 1]) for (let z = 0; z < 4; z++) shapes.push({ name: ARR[q + ',' + z] || 'q' + q + 'z' + z, q, z });
        else if (shapeF.k === 'FARR') for (const q of [0, 1]) for (const s of [0, 1]) shapes.push({ name: FARR[q + ',' + s] || 'q' + q + 's' + s, q, s });
        else for (const q of [0, 1]) shapes.push({ name: shapeF.k === 'QL' ? ['8b', '16b'][q] : ['64', '128'][q], q });
      }
      const alias = (o.alias || []).map(parseAlias);
      const where = (o.where || '').split(' ').filter(Boolean).map((s) => { const [l, vs] = s.split('='); return { l, vs: vs.split(',').map(Number) }; });
      const e = { name: o.name, op: o.op, cls: o.class, asm: o.asm, alias, mask, val, pos, fields, shapeF, where,
                  args: fields.filter((f) => !SHAPEK.has(f.k)), shapes, fmap: Object.fromEntries(fields.map((f) => [f.l, f])) };
      ops.push(e);
      if (shapes.length) for (const s of shapes) byName.set(o.op + '.' + s.name, { e, s });
      else byName.set(o.op, { e, s: null });
    }
    return { ops, byName, classes: [...new Set(ops.map((o) => o.cls))] };
  }

  // ---------------------------------------------------------------------------------------------- registers
  function regText(kind, n, form) {
    if (form !== 'x') return LETTERS[n];
    switch (kind) {
      case 'X': return n === 31 ? 'xzr' : 'x' + n;
      case 'XS': return n === 31 ? 'sp' : 'x' + n;
      case 'W': return n === 31 ? 'wzr' : 'w' + n;
      case 'WS': return n === 31 ? 'wsp' : 'w' + n;
      case 'V': return 'v' + n;
      case 'D': return 'd' + n;
    }
    return String(n);
  }

  // ---------------------------------------------------------------------------------------------- line -> word
  function put(e, st, letter, v) {
    const bits = e.pos[letter];
    if (!bits) throw new Error('no field ' + letter);
    if (!Number.isInteger(v) || v < 0 || v >= 2 ** bits.length) throw new Error('field ' + letter + ' out of range');
    for (let j = 0; j < bits.length; j++) st.w = (st.w | (((v >>> (bits.length - 1 - j)) & 1) << bits[j])) >>> 0;
  }
  const mod = (v, n) => ((v % 2 ** n) + 2 ** n) % 2 ** n;

  function parseArg(f, a, e, idx, labels) {
    const k = f.k;
    if (REGK.has(k)) { if (a.length !== 1 || !LETTERS.includes(a)) throw new Error('bad register ' + a); return LETTERS.indexOf(a); }
    if (k === 'VE') { const r = LETTERS.indexOf(a[0]); const ix = Number(a.slice(1)); if (r < 0 || !/^[0-9]+$/.test(a.slice(1))) throw new Error('bad element ' + a); return [r, ix]; }
    if (k === 'C') { const c = COND.indexOf(a); if (c < 0) throw new Error('bad condition ' + a); return c; }
    if (BRK.has(k)) {
      if (labels.has(a)) return labels.get(a) * 4 - idx * 4;
      if (/^@[+-][0-9]+$/.test(a)) return Number(a.slice(1));
      throw new Error('bad target ' + a);
    }
    if (!/^-?[0-9]+$/.test(a)) throw new Error('bad number ' + a);
    return Number(a);
  }

  /** Pack parsed values into the word. */
  function pack(e, shape, vals) {
    const st = { w: e.val };
    if (shape) { put(e, st, 'q', shape.q); if ('z' in shape) put(e, st, 'z', shape.z); if ('s' in shape) put(e, st, 's', shape.s); }
    for (const f of e.args) {
      const v = vals[f.l], k = f.k;
      if (k === 'VE') { put(e, st, 'M', v[0] >> 4); put(e, st, 'm', v[0] & 15); put(e, st, 'H', v[1] >> 1); put(e, st, 'L', v[1] & 1); }
      else if (k === 'ADR') { const u = mod(v, 21); put(e, st, 'i', u >>> 2); put(e, st, 'l', u & 3); }
      else if (k === 'B26' || k === 'B19') { if (v % 4) throw new Error('unaligned target'); put(e, st, 'i', mod(v / 4, k === 'B26' ? 26 : 19)); }
      else if (k === 'S') put(e, st, f.l, mod(v, e.pos[f.l].length));
      else put(e, st, f.l, v);
    }
    return st.w;
  }

  /** Spell parsed values the canonical way: [{kind, text, reg?, target?}] (letters form). */
  function spell(e, vals, idx, labelAt) {
    const out = [];
    for (const f of e.args) {
      const v = vals[f.l], k = f.k;
      if (REGK.has(k)) out.push({ k, text: LETTERS[v], reg: { kind: k, n: v } });
      else if (k === 'VE') out.push({ k, text: LETTERS[v[0]] + v[1], reg: { kind: 'V', n: v[0], ix: v[1] } });
      else if (k === 'C') out.push({ k, text: COND[v] });
      else if (BRK.has(k)) { const t = labelAt.get(idx * 4 + v); out.push(t ? { k, text: t, target: t } : { k, text: '@' + sgn(v) }); }
      else out.push({ k, text: String(v) });
    }
    while (out.length && out[out.length - 1].text === '0' && (out[out.length - 1].k === 'U' || out[out.length - 1].k === 'S')) out.pop();
    return out;
  }

  // ---------------------------------------------------------------------------------------------- conventional spelling
  const tz = (v) => { let n = 0; while (v && !(v & 1)) { v >>= 1; n++; } return n; };
  const ARRQ = [['8b', '16b'], ['4h', '8h'], ['2s', '4s'], ['1d', '2d']];
  function bitmask(N, immr, imms) {   // DecodeBitMasks, 64-bit
    const x = (N << 6) | (~imms & 63);
    if (!x) return '?';
    const len = 31 - Math.clz32(x), esize = 1n << BigInt(len), lv = esize - 1n;
    const S = BigInt(imms) & lv, R = BigInt(immr) & lv;
    let w = (1n << (S + 1n)) - 1n;
    w = ((w >> R) | (w << (esize - R))) & ((1n << esize) - 1n);
    let r = 0n;
    for (let s = 0n; s < 64n; s += esize) r |= w << s;
    return '0x' + r.toString(16);
  }
  const shiftEsize = (i) => { const h = (i >> 3) & 15; return h >= 8 ? 64 : h >= 4 ? 32 : h >= 2 ? 16 : h ? 8 : 0; };
  const FILTERS = {
    ext: (v) => ['uxtb', 'uxth', 'uxtw', 'lsl', 'sxtb', 'sxth', 'sxtw', 'sxtx'][v],
    shift: (v) => ['lsl', 'lsr', 'asr', 'ror'][v],
    sh12: (v) => (v ? ', lsl #12' : ''),
    sh16: (v) => (v ? ', lsl #' + 16 * v : ''),
    x2: (v) => v * 2,
    x8: (v) => v * 8,
    b: (v) => (v ? '16b' : '8b'),
    s: (v) => (v ? '4s' : '2s'),
    tgt: (v, vals, c) => { const t = c.labelAt.get(c.idx * 4 + v); return '#' + sgn(v) + (t ? ' <' + t + '>' : ''); },
    bm: (v, vals) => bitmask(vals.N, vals.r, vals.k),
    shT: (v, vals) => { const es = shiftEsize(v); return es ? { 8: ARRQ[0], 16: ARRQ[1], 32: ARRQ[2], 64: ARRQ[3] }[es][vals.q] : '?'; },
    inv: (v) => COND[v ^ 1],
    movnimm: (v, vals) => '0x' + (~(v << (16 * vals.h)) >>> 0).toString(16),
    sub63: (v) => 63 - v,
    movimm: (v, vals) => '0x' + (BigInt(v) << BigInt(16 * vals.h)).toString(16),
    shl: (v) => v - (shiftEsize(v) || 0),
    dupT: (v, vals) => (v & 31 ? ARRQ[Math.min(tz(v & 31), 3)][vals.q] : '?'),
    el: (v) => 'bhsd'[Math.min(tz(v & 31), 3)],
    idx: (v) => (v & 31) >> (tz(v & 31) + 1),
    wx: (v, vals, c, f) => regText(tz(vals.i & 31) === 3 ? 'X' : 'W', v, 'x'),
    fp8: (v) => { const a = v >> 7, b = (v >> 6) & 1, cd = (v >> 4) & 3, fl = v & 15; const ex = ((b ^ 1) << 2 | cd) - 3; const x = (a ? -1 : 1) * (16 + fl) / 16 * 2 ** ex; return Number.isInteger(x) ? x.toFixed(1) : String(x); },
    ve: (v, vals) => { const el = vals.T.slice(-1); return 'v' + v[0] + '.' + el + '[' + (el === 'd' ? v[1] >> 1 : v[1]) + ']'; },
    list: (v, vals, c) => {
      const n = { 7: 1, 10: 2, 6: 3, 2: 4 }[vals.o] || 1; const r = [];
      for (let j = 0; j < n; j++) r.push('v' + ((v + j) % 32) + '.' + vals.T);
      return r.join(', ');
    },
  };
  /** The conventional spelling: the first alias that matches, else the plain asm template. */
  function asmText(e, vals, idx, labelAt, plain) {
    let t = e.asm;
    if (!plain) for (const a of e.alias) {
      if (a.conds.every((k) => ((vals[k.l] === (k.ref ? vals[k.rhs] + k.plus : k.rhs)) !== k.ne))) { t = a.asm; break; }
    }
    const c = { idx, labelAt };
    return t.replace(/\{([A-Za-z])(?::([A-Za-z0-9]+))?\}/g, (m, l, flt) => {
      const f = e.fmap[l], v = vals[l];
      if (flt) { if (!FILTERS[flt]) return m; return String(FILTERS[flt](v, vals, c, f)); }
      if (l === 'T') return vals.T;
      if (!f) return m;
      if (REGK.has(f.k)) return regText(f.k, v, 'x');
      if (f.k === 'C') return COND[v];
      return String(v);
    });
  }

  // ---------------------------------------------------------------------------------------------- listing model
  const f32 = new Float32Array(1), u32 = new Uint32Array(f32.buffer);
  const LABEL = /^L[1-9][0-9]*:$/;

  /** items: [{t:'text', s}] and [{t:'el', tag, attrs, text}] in document order. Returns {rows, words}. */
  function analyze(items, T) {
    const rows = [], labels = new Map(), labelAt = new Map();
    let n = 0;
    for (const it of items) {
      if (it.t === 'el') { rows.push({ k: 'el', tag: it.tag, attrs: it.attrs, text: it.text, at: n }); continue; }
      for (const s of it.s.split('\n')) {
        if (!s) continue;
        if (LABEL.test(s)) { const name = s.slice(0, -1); rows.push({ k: 'label', name, at: n }); labels.set(name, n); labelAt.set(4 * n, name); }
        else rows.push({ k: 'w', s, idx: n++ });
      }
    }
    const words = [];
    for (const r of rows) {
      if (r.k !== 'w') continue;
      const s = r.s;
      try {
        let m;
        if ((m = /^\.f (-?[0-9]+(?:\.[0-9]+)?)$/.exec(s))) {
          f32[0] = Number(m[1]); r.word = u32[0]; r.cls = 'data'; r.what = 'float32 ' + m[1];
          r.parts = { op: '.f', fields: [{ k: 'N', text: m[1] }] };
        } else if ((m = /^\.([wi]) ([0-9a-f]{8})$/.exec(s))) {
          r.word = parseInt(m[2], 16) >>> 0;
          r.cls = m[1] === 'w' ? 'data' : 'raw';
          r.what = m[1] === 'w' ? 'data word, unsigned ' + r.word : 'code word outside the encoding table';
          r.parts = { op: '.' + m[1], fields: [{ k: 'N', text: m[2] }] };
        } else {
          const toks = s.split(' '), hit = T.byName.get(toks[0]);
          if (!hit) throw new Error('no admitted encoding spells ' + toks[0]);
          const { e, s: shape } = hit, args = toks.slice(1), vals = {};
          if (args.length > e.args.length) throw new Error('too many fields');
          while (args.length < e.args.length) {
            const f = e.args[args.length];
            if (f.k !== 'U' && f.k !== 'S') throw new Error('missing field ' + f.l);
            args.push('0');
          }
          e.args.forEach((f, j) => { vals[f.l] = parseArg(f, args[j], e, r.idx, labels); });
          if (shape) { vals.T = shape.name; vals.q = shape.q; }
          r.word = pack(e, shape, vals);
          for (const w of e.where) {   // a field the encoding's ids fix to a few values (a64.toml `where`)
            let v = 0;
            for (const bit of e.pos[w.l]) v = v * 2 + ((r.word >>> bit) & 1);
            if (!w.vs.includes(v)) throw new Error('field ' + w.l + ' = ' + v + ' is outside this encoding (' + w.vs.join(', ') + ')');
          }
          r.cls = e.cls; r.e = e; r.vals = vals;
          r.parts = { op: toks[0], fields: spell(e, vals, r.idx, labelAt) };
          const again = [toks[0]].concat(r.parts.fields.map((x) => x.text)).join(' ');
          if (again !== s) r.warn = 'not canonical; the canonical spelling is: ' + again;
          r.what = asmText(e, vals, r.idx, labelAt);
          const pl = asmText(e, vals, r.idx, labelAt, true);
          if (pl !== r.what) r.plain = pl;
        }
      } catch (err) { r.err = err.message; r.cls = 'err'; r.word = null; }
      words.push(r.word);
    }
    return { rows, words, labels, labelAt };
  }

  // ---------------------------------------------------------------------------------------------- DOM
  const CSS = `
ilk-mc[enhanced]{--bg:#fbfaf7;--fg:#222;--mut:#777;--hl:#ffe58a;--bd:#d8d4c8;
 --alu:#1d4ed8;--logic:#7e22ce;--move:#0369a1;--branch:#c2410c;--mem:#15803d;--vint:#a16207;--vmove:#4d7c0f;--vfp:#be185d;--vmem:#0f766e;--data:#6b7280;--raw:#b91c1c;--err:#b91c1c;
 background:var(--bg);color:var(--fg);border:1px solid var(--bd);border-radius:6px;padding:.6em .8em;margin:.5em;line-height:1.45;font-size:14px;position:relative;overflow-x:auto}
@media (prefers-color-scheme:dark){ilk-mc[enhanced]{--bg:#16181c;--fg:#d6d6d6;--mut:#8a8f98;--hl:#5b4a00;--bd:#33373d;
 --alu:#7aa2ff;--logic:#c792ea;--move:#5cc8f0;--branch:#ff9966;--mem:#7fd27f;--vint:#e6c45c;--vmove:#a5d65a;--vfp:#ff7eb6;--vmem:#4fd1c5;--data:#9aa0a6;--raw:#ff6b6b;--err:#ff6b6b}}
ilk-mc[enhanced]:before{display:none}
ilk-mc[enhanced] .bar{display:flex;flex-wrap:wrap;gap:.4em;align-items:center;margin-bottom:.5em;font:12px system-ui,sans-serif;white-space:normal}
ilk-mc[enhanced] .bar button{font:inherit;color:var(--fg);background:transparent;border:1px solid var(--bd);border-radius:4px;padding:1px 7px;cursor:pointer}
ilk-mc[enhanced] .bar button[aria-pressed=true]{background:var(--hl)}
ilk-mc[enhanced] .bar .chip{border-color:currentColor;padding:0 6px}
ilk-mc[enhanced] .bar .chip.on{background:var(--hl)}
ilk-mc[enhanced] .bar .sep{flex:1}
ilk-mc[enhanced] .row{display:block;padding:0 .3em;border-radius:3px}
ilk-mc[enhanced] .ln{color:var(--cc)}
ilk-mc[enhanced] .ln:hover{background:color-mix(in srgb,var(--cc) 14%,transparent)}
ilk-mc[enhanced] .op{font-weight:600}
ilk-mc[enhanced] .f-U,ilk-mc[enhanced] .f-S,ilk-mc[enhanced] .f-N{color:var(--fg)}
ilk-mc[enhanced] .f-C{color:var(--branch)}
ilk-mc[enhanced] .lnk{color:var(--branch);text-decoration:underline dotted;cursor:pointer}
ilk-mc[enhanced] .lab{color:var(--branch);font-weight:700;cursor:pointer}
ilk-mc[enhanced] .lab:hover{text-decoration:underline}
ilk-mc[enhanced] .g{display:none;color:var(--mut);margin-right:1.2em;user-select:none}
ilk-mc[enhanced][data-gutter] .g{display:inline}
ilk-mc[enhanced] .c-err{color:var(--err);text-decoration:wavy underline}
ilk-mc[enhanced] .dim{opacity:.28}
ilk-mc[enhanced] .hl{background:var(--hl)}
ilk-mc[enhanced] .flash{animation:ilkmcflash 1.2s ease-out}
@keyframes ilkmcflash{from{background:var(--hl);outline:2px solid var(--branch)}to{background:transparent;outline:0 solid transparent}}
ilk-mc[enhanced] ilk-note{display:block;white-space:pre-wrap;color:var(--mut);font-style:italic}
ilk-mc[enhanced] ilk-note:before{content:'// '}
ilk-mc[enhanced] ilk-inv,ilk-mc[enhanced] ilk-region{display:block;color:var(--fg);background:color-mix(in srgb,var(--mem) 12%,transparent);border-left:3px solid var(--mem);padding-left:.5em;margin:1px 0;white-space:normal}
ilk-mc[enhanced] ilk-region{border-left-color:var(--vint);background:color-mix(in srgb,var(--vint) 12%,transparent)}
.ilk-tip{position:fixed;z-index:9;pointer-events:none;background:#111;color:#f2f2f2;border-radius:4px;padding:3px 8px;font:12px/1.4 ui-monospace,monospace;white-space:pre;box-shadow:0 2px 8px #0006;max-width:60ch}
.ilk-tip b{color:#ffd479}`;
  const CLASSNAME = { alu: 'alu', logic: 'logic', move: 'move/addr', branch: 'branch', mem: 'mem', vint: 'simd int', vmove: 'simd move', vfp: 'simd fp', vmem: 'simd mem', data: 'data', raw: 'raw' };

  function ensureCss() {
    if (document.getElementById('ilk-mc-css')) return;
    const s = document.createElement('style'); s.id = 'ilk-mc-css'; s.textContent = CSS; document.head.append(s);
  }
  function el(tag, cls, text) { const x = document.createElement(tag); if (cls) x.className = cls; if (text != null) x.textContent = text; return x; }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }

  const IlkMc = typeof HTMLElement === 'undefined' ? null : class IlkMc extends HTMLElement {
    connectedCallback() {
      if (this._done) return;
      if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', () => this.connectedCallback(), { once: true }); return; }
      const T = TABLES && TABLES[this.getAttribute('isa')];
      if (!T) return;                       // unknown ISA: leave the static listing alone
      this._done = true;
      this.T = T.c || (T.c = compile(T));
      const items = [];
      for (const n of Array.from(this.childNodes)) {
        if (n.nodeType === 3) items.push({ t: 'text', s: n.data });
        else if (n.nodeType === 1) items.push({ t: 'el', tag: n.localName, attrs: Array.from(n.attributes).map((a) => [a.name, a.value]), text: n.textContent });
      }
      this.model = analyze(items, this.T);
      this.form = store('ilk-mc.regs') === 'x' ? 'x' : 'a';
      this.focusCls = null; this.back = [];
      this.setAttribute('enhanced', '');
      ensureCss();
      this.build();
    }
    build() {
      const { rows } = this.model;
      this.textContent = '';
      const bar = el('div', 'bar');
      this.bRegs = el('button'); this.bRegs.title = 'Register names: one letter (g) or the usual form (x6)';
      this.bRegs.onclick = () => { this.form = this.form === 'a' ? 'x' : 'a'; store('ilk-mc.regs', this.form); this.regs(); };
      this.bGut = el('button', null, 'offset + hex'); this.bGut.title = 'Show each word\'s byte offset and raw hex in a gutter';
      this.bGut.onclick = () => { const on = this.toggleAttribute('data-gutter'); this.bGut.setAttribute('aria-pressed', on); };
      this.bGut.setAttribute('aria-pressed', 'false');
      this.bBack = el('button', null, '↩ back'); this.bBack.title = 'Return to where you jumped from'; this.bBack.disabled = true;
      this.bBack.onclick = () => { const p = this.back.pop(); if (p) this.go(p, true); this.bBack.disabled = !this.back.length; };
      bar.append(this.bRegs, this.bGut, this.bBack, el('span', 'sep'));
      const seen = new Set(rows.filter((r) => r.cls).map((r) => r.cls));
      for (const c of [...this.T.classes, 'data', 'raw']) {
        if (!seen.has(c)) continue;
        const b = el('button', 'chip', CLASSNAME[c] || c); b.style.color = 'var(--' + c + ')'; b.dataset.cls = c;
        b.title = 'Focus this class'; b.onclick = () => this.focus(c); bar.append(b);
      }
      this.append(bar);
      this.rowEl = new Map(); this.labEl = new Map(); this.refs = new Map();
      for (const r of rows) this.append(this.makeRow(r));
      this.regs();
      this.tip = el('div', 'ilk-tip'); this.tip.hidden = true; this.append(this.tip);
      this.addEventListener('mousemove', (ev) => this.hover(ev));
      this.addEventListener('mouseleave', () => { this.tip.hidden = true; });
      this.addEventListener('click', (ev) => this.click(ev));
    }
    makeRow(r) {
      if (r.k === 'el') {
        const x = document.createElement(r.tag);
        for (const [a, v] of r.attrs) x.setAttribute(a, v);
        x.textContent = r.text; return x;
      }
      const row = el('div', 'row');
      if (r.k === 'label') {
        const l = el('span', 'lab', r.name + ':'); l.dataset.label = r.name; row.append(l); this.labEl.set(r.name, row); row.dataset.label = r.name; return row;
      }
      row.classList.add('ln', 'c-' + r.cls); row.style.setProperty('--cc', 'var(--' + r.cls + ')'); row.dataset.i = r.idx; row.dataset.cls = r.cls;
      this.rowEl.set(r.idx, row);
      if (r.err) { row.append(el('span', null, r.s)); row.title = r.err; return row; }
      row.append(el('span', 'g', '+0x' + (r.idx * 4).toString(16).padStart(4, '0') + '  ' + hex8(r.word)));
      row.append(el('span', 'op', r.parts.op));
      r.fieldEls = [];
      for (const f of r.parts.fields) {
        row.append(' ');
        const s = el('span', 'f-' + f.k, f.text); s.dataset.k = f.k;
        if (f.target) { s.classList.add('lnk'); s.dataset.go = f.target; (this.refs.get(f.target) || this.refs.set(f.target, []).get(f.target)).push(row); }
        if (f.reg) { s._reg = f.reg; r.fieldEls.push(s); }
        row.append(s);
      }
      return row;
    }
    regs() {
      for (const r of this.model.rows) for (const s of r.fieldEls || []) {
        const g = s._reg; s.textContent = g.ix != null ? regText('V', g.n, this.form) + (this.form === 'x' ? '[' + g.ix + ']' : g.ix) : regText(g.kind, g.n, this.form);
      }
      this.bRegs.textContent = this.form === 'a' ? 'registers: g  → x6' : 'registers: x6  → g';
    }
    focus(c) {
      this.focusCls = this.focusCls === c ? null : c;
      for (const row of this.rowEl.values()) row.classList.toggle('dim', !!this.focusCls && row.dataset.cls !== this.focusCls);
      for (const b of this.querySelectorAll('.chip')) b.classList.toggle('on', b.dataset.cls === this.focusCls);
    }
    go(row, quiet) {
      row.scrollIntoView({ block: 'center', behavior: 'smooth' });
      row.classList.remove('flash'); void row.offsetWidth; row.classList.add('flash');
    }
    click(ev) {
      const t = ev.target.closest('[data-go],[data-label]');
      if (!t || !this.contains(t)) return;
      if (t.dataset.go) {                       // a branch: jump to the label
        const dst = this.labEl.get(t.dataset.go); if (!dst) return;
        this.back.push(t.closest('.row')); this.bBack.disabled = false; this.go(dst);
      } else {                                  // a label: light up everything that branches to it
        const rs = this.refs.get(t.dataset.label) || [], on = !rs.length || !rs[0].classList.contains('hl');
        for (const r of rs) r.classList.toggle('hl', on);
        t.closest('.row').classList.toggle('hl', on);
      }
    }
    hover(ev) {
      const row = ev.target.closest && ev.target.closest('.ln');
      if (!row || !this.contains(row)) { this.tip.hidden = true; return; }
      const r = this.model.rows.find((x) => x.k === 'w' && x.idx === +row.dataset.i);
      const tip = this.tip;
      tip.textContent = '';
      if (r.err) tip.append(r.err);
      else {
        const note = r.warn ? '\n' + r.warn : '';
        tip.append('+0x' + (r.idx * 4).toString(16).padStart(4, '0') + '   0x' + hex8(r.word) + '\n', el('b', null, r.what), r.plain ? '\n= ' + r.plain : '', note);
      }
      tip.hidden = false;
      const w = tip.offsetWidth, h = tip.offsetHeight;
      tip.style.left = Math.max(4, Math.min(ev.clientX + 14, innerWidth - w - 8)) + 'px';
      tip.style.top = (ev.clientY + 18 + h > innerHeight ? ev.clientY - h - 10 : ev.clientY + 18) + 'px';
    }
  };

  const api = { compile, analyze, asmText, FILTERS, TABLES, regText, hex8, IlkMc };
  if (typeof customElements !== 'undefined' && typeof document !== 'undefined') {
    if (TABLES) for (const k of Object.keys(TABLES)) TABLES[k].c = compile(TABLES[k]);
    if (!customElements.get('ilk-mc')) customElements.define('ilk-mc', IlkMc);
  } else if (typeof module !== 'undefined') {
    if (TABLES) for (const k of Object.keys(TABLES)) TABLES[k].c = compile(TABLES[k]);
    module.exports = api;
  }
})(typeof globalThis !== 'undefined' ? globalThis : this);
