// node ilk/mc/test_mc.js CASES.json   (run by test_mc.py, which makes the cases with mclist.py)
// Each case is a listing's body lines and its words: ilk-mc.js must read the same words, with no error. Its reader also
// writes each word again and refuses a line that differs, so this covers both directions. Every line must have plain words, the closest there are.
'use strict';
const fs = require('fs');
const M = require('./ilk-mc.js');
const T = M.TABLES.a64.c, closest = require('./test_say.js');
let bad = 0, words = 0;
for (const c of JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))) {
  const a = M.analyze([{ t: 'text', s: c.lines.join('\n') + '\n' }], T);
  const errs = a.rows.filter((r) => r.err).map((r) => `${r.s}: ${r.err}`);
  a.words.forEach((w, i) => { if (w !== null && w !== c.words[i]) errs.push(`word ${i}: got ${w}, want ${c.words[i]}`); });
  for (const r of a.rows) if (r.k === 'w') errs.push(...closest('a64', r.s));
  if (a.words.length !== c.words.length) errs.push(`${a.words.length} words, want ${c.words.length}`);
  for (const e of errs.slice(0, 3)) console.log(`FAIL ${c.name}: ${e}`);
  bad += errs.length;
  words += c.words.length;
}
console.log(`${bad ? 'FAIL' : 'ok'}: ${words} words read and written again by ilk-mc.js, ${bad} wrong`);
process.exit(bad ? 1 : 0);
