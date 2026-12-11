// node ilk/mc/test_mc.js CASES.json   (run by test_mc.py; cases are made from the prototype listing renderer)
// For every case: parse its listing lines with ilk-mc.js and require the same words, then print how the hover
// spelling compares with objdump's mnemonic where objdump text is given.
'use strict';
const fs = require('fs');
const path = require('path');
const M = require('./ilk-mc.js');
const T = M.TABLES.a64.c;
const cases = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
let bad = 0;
const names = new Set();
for (const o of T.ops) for (const k of T.byName.keys()) names.add(k);
if (T.byName.size < T.ops.length) { console.log('FAIL: op names collide after shape suffix'); bad++; }

for (const c of cases) {
  const a = M.analyze([{ t: 'text', s: c.lines.join('\n') + '\n' }], T);
  let diff = 0, errs = 0, warn = 0, mism = 0;
  if (a.words.length !== c.words.length) { console.log(`FAIL ${c.name}: ${a.words.length} words, want ${c.words.length}`); bad++; continue; }
  a.words.forEach((w, i) => { if (w !== c.words[i]) { if (diff++ < 3) console.log(`FAIL ${c.name} word ${i}: got ${w >>> 0} want ${c.words[i]}`); } });
  const code = a.rows.filter((r) => r.k === 'w');
  for (const r of code) { if (r.err) { errs++; console.log('ERR', c.name, r.s, r.err); } if (r.warn) warn++; }
  if (c.objdump) {
    // compare conventional spelling with objdump's mnemonic family; aliases (mov, cmp, lsl...) differ by design
    code.forEach((r, i) => {
      if (!r.e) return;
      const od = c.objdump[i].trim().split(/\s+/)[0], mine = r.what.split(' ')[0].replace(/\..*/, '');
      if (od !== mine && od.replace(/\..*/, '') !== mine) { if (mism++ < 40) console.log(`  alias: ${c.name}[${i}] objdump "${c.objdump[i].trim()}"  vs ours "${r.what}"`); }
    });
  }
  console.log(`${diff || errs || warn ? 'FAIL' : 'ok  '} ${c.name}: ${a.words.length} words, ${diff} differ, ${errs} errors, ${warn} non-canonical${c.objdump ? ', ' + mism + ' mnemonics differ from objdump (aliases)' : ''}`);
  bad += diff + errs + warn;
}
process.exit(bad ? 1 : 0);
