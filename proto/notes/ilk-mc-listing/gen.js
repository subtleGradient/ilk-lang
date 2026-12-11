// gen.js: generator components for machine-code listings (hello.ilk experiment, 2026-12-09).
//
// A listing may wrap generated lines in <ilk-gen use="NAME" ...attrs>...</ilk-gen>. The wrapped lines are the
// truth: they are what becomes binary, and reading the binary ignores the wrapper (a reformat, not a build). The
// wrapper records how the lines were made, so a checker can re-run NAME(attrs) and refuse a listing whose committed
// lines no longer match. Generators are pure functions: attrs -> {words, kinds} ('d' data, 'x' code).
//
//   node gen.js NAME '{"attr": "value", ...}'   prints {"words": [...], "kinds": "..."} as JSON
'use strict';

const unescape = (s) => s.replace(/\\(n|t|0|\\)/g, (_, c) => ({ n: '\n', t: '\t', 0: '\0', '\\': '\\' })[c]);

const xreg = (r) => {
  const m = /^x([12]?[0-9]|30)$/.exec(r);
  if (!m) throw new Error(`reg="${r}" is not x0..x30`);
  return Number(m[1]);
};
const textBytes = (text) => [...Buffer.from(unescape(text), 'utf8')];

// Each generator gets its own attributes and the document: every <ilk-gen> block's attributes, in order. That is the
// DOM-as-truth idea: a component may derive its words from other parts of the listing instead of repeating them.
const GEN = {
  // movzlen reg="x2" ref="msg": movz <reg>, #<byte length of the ascii block with id=ref>. The length is derived, so
  // editing the text can't leave a stale constant behind.
  movzlen({ reg, ref }, doc) {
    const src = doc.find((b) => b.id === ref && b.use === 'ascii');
    if (!src) throw new Error(`movzlen: no <ilk-gen use="ascii" id="${ref}">`);
    const n = textBytes(src.text).length;
    if (n >= 1 << 16) throw new Error('movzlen: length needs more than 16 bits');
    return { words: [(0xd2800000 | n << 5 | xreg(reg)) >>> 0], kinds: 'x' };
  },
  // ascii text="Hello\n": the UTF-8 bytes, zero-padded to whole words, little-endian.
  ascii({ text }) {
    const bytes = textBytes(text);
    while (bytes.length % 4) bytes.push(0);
    const words = [];
    for (let i = 0; i < bytes.length; i += 4)
      words.push((bytes[i] | bytes[i + 1] << 8 | bytes[i + 2] << 16 | bytes[i + 3] << 24) >>> 0);
    return { words, kinds: 'd'.repeat(words.length) };
  },
};

if (require.main === module) {
  const [name, json, docJson] = process.argv.slice(2);
  if (!GEN[name]) { console.error(`gen.js: no generator ${name}`); process.exit(2); }
  process.stdout.write(JSON.stringify(GEN[name](JSON.parse(json || '{}'), JSON.parse(docJson || '[]'))) + '\n');
}
module.exports = { GEN };
