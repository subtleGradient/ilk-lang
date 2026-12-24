// The words of a line (say.toml), for test_mc.js and test_mc_wasm.js: closest(isa, line) gives what is wrong with them, as a list.
// Several rows can fit one line, and the first one speaks. So the first must be the closest: a later row that leaves less of the line
// unread is hidden. (`i32.load8_u` was once told as "put the 4 bytes there", because the row for `i32.load…` stood before its own.)
'use strict';
const M = require('./ilk-mc.js'), seen = new Set();
const unread = (r) => (r[1].groups && r[1].groups.rest || '').length;
module.exports = (isa, line) => {
  const l = line.trim(); if (seen.has(isa + l)) return []; seen.add(isa + l);
  const first = M.sayRow(isa, l), out = []; if (!first) return [`no words for \`${l}\``];
  for (let r = M.sayRow(isa, l, first[0] + 1); r; r = M.sayRow(isa, l, r[0] + 1)) if (unread(r) < unread(first)) out.push(`\`${l}\` is told by \`${M.SAY[isa][first[0]]}\`, but \`${M.SAY[isa][r[0]]}\` is closer`);
  return out;
};
