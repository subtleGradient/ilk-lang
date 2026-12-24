// node ilk/mc/test_mc_wasm.js CASES.json   (run by test_mc.py, which makes the cases with wasm.py)
// Each case is a WebAssembly listing's body lines and, per line, the bytes wasm.py gives it (an instruction's, or a line's
// own `(@bytes …)`/`(@raw …)`), or null, and the module. ilk-mc.js must give every line the same bytes, with no error, assemble
// the same module, and have plain words for every line, the closest there are.
'use strict';
const fs = require('fs');
const M = require('./ilk-mc.js');
const T = M.TABLES.wasm.c, closest = require('./test_say.js');
let bad = 0, lines = 0;
for (const c of JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))) {
  const a = M.analyzeWasm([{ t: 'text', s: c.lines.join('\n') + '\n' }], T);
  const rows = a.rows.filter((r) => r.k === 'w'), errs = [];
  if (rows.length !== c.bytes.length) errs.push(`${rows.length} rows, want ${c.bytes.length}`);
  rows.forEach((r, i) => {
    const got = r.err ? 'error: ' + r.err : r.bytes ? r.bytes.map((x) => x.toString(16).padStart(2, '0')).join('') : null;
    if (got !== c.bytes[i]) errs.push(`line ${i + 1} \`${r.s.trim()}\`: got ${got}, want ${c.bytes[i]}`);
  });
  for (const r of rows) errs.push(...closest('wasm', r.s));
  try {
    const got = Buffer.from(M.assembleWasm(a.rows, T)).toString('hex');
    if (got !== c.module) errs.push(`assembleWasm: ${got.length / 2} bytes, want ${c.module.length / 2}; first difference at byte ${[...got].findIndex((x, i) => x !== c.module[i]) >> 1}`);
  } catch (e) { errs.push('assembleWasm: ' + e.message); }
  for (const e of errs.slice(0, 3)) console.log(`FAIL ${c.name}: ${e}`);
  bad += errs.length;
  lines += rows.length;
}
console.log(`${bad ? 'FAIL' : 'ok'}: ${lines} WebAssembly lines read by ilk-mc.js, ${bad} wrong`);
process.exit(bad ? 1 : 0);
