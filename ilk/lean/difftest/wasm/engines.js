// engines.js: run the differential test's cases (gen.py) in a JavaScript engine. The same file runs in three:
//   node engines.js CASES OUT                    V8
//   js engines.js CASES OUT                      SpiderMonkey's shell (it prints; the runner redirects)
//   jsc engines.js -- CASES OUT                  JavaScriptCore's shell
// A plain script (no import, no top-level await), so that all three load it the same way.
// One output line per module: {"id", "engine", "out": [per case: [trapped, results, window after, changed bytes outside
// the window, pages, globals]]}. Results are typed strings of their bits ("i32:4294967295", "i64:...", "f64:..."),
// the window is hex, changed bytes are [address, byte] for every nonzero byte outside the window (all of memory is zero
// there before the call), and globals are typed strings. A module the engine refuses is {"id", "engine", "error"}.
/* global print, read, readFile, scriptArgs, arguments, os */
const isNode = typeof process !== 'undefined' && process.versions && process.versions.node;
let args, readText, emit, engine;
if (isNode) {
  const fs = process.getBuiltinModule('node:fs');
  args = process.argv.slice(2);
  readText = (p) => fs.readFileSync(p, 'utf8');
  const fd = fs.openSync(args[1], 'w');
  emit = (s) => fs.writeSync(fd, s + '\n');
  engine = 'v8 node ' + process.version;
} else if (typeof scriptArgs !== 'undefined') {
  args = scriptArgs;
  readText = (p) => os.file.readFile(p);
  emit = (s) => print(s);
  engine = 'spidermonkey';
} else {
  args = arguments;
  readText = (p) => readFile(p);
  emit = (s) => print(s);
  engine = 'javascriptcore';
}

const hex = (s) => { const b = new Uint8Array(s.length / 2); for (let i = 0; i < b.length; i++) b[i] = parseInt(s.substr(2 * i, 2), 16); return b; };
const toHex = (b) => { let s = ''; for (let i = 0; i < b.length; i++) s += (b[i] < 16 ? '0' : '') + b[i].toString(16); return s; };
const f64 = new DataView(new ArrayBuffer(8));
function arg(t, v) {
  if (t === 'i32') return Number(BigInt.asIntN(32, BigInt(v)));
  if (t === 'i64') return BigInt.asIntN(64, BigInt(v));
  throw new Error('argument type ' + t);
}
function res(t, x) {
  if (t === 'i32') return 'i32:' + (x >>> 0);
  if (t === 'i64') return 'i64:' + BigInt.asUintN(64, x).toString();
  if (t === 'f64') { f64.setFloat64(0, x, true); return 'f64:' + f64.getBigUint64(0, true).toString(); }
  throw new Error('result type ' + t);
}

for (const line of readText(args[0]).split('\n')) {
  if (!line) continue;
  const m = JSON.parse(line);
  let inst, mod;
  const out = [];
  try {
    mod = new WebAssembly.Module(hex(m.wasm));
    inst = new WebAssembly.Instance(mod, {});
  } catch (e) {
    emit(JSON.stringify({id: m.id, engine, error: String(e)}));
    continue;
  }
  const globals = m.lean.globals.map((_, j) => j);
  let prevWin = null;
  for (const c of m.cases) {
    if (m.fresh) inst = new WebAssembly.Instance(mod, {});
    const ex = inst.exports;
    const mem = ex.memory;
    if (mem) {
      const u8 = new Uint8Array(mem.buffer);
      if (m.writes || m.fresh) u8.fill(0);
      else if (prevWin) u8.fill(0, prevWin[0], prevWin[0] + prevWin[1]);
      if (c.win) { u8.set(hex(c.win[1]), c.win[0]); prevWin = [c.win[0], c.win[1].length / 2]; }
    }
    if (c.glob) c.glob.forEach(([t, v], j) => { ex['g' + j].value = arg(t, v); });
    const [ps, rs] = m.lean.types[m.lean.funcs[c.f].type];
    let trapped = 0;
    let r = [];
    try {
      const x = ex['f' + c.f](...c.args.map(([t, v]) => arg(t, v)));
      r = rs.length === 0 ? [] : rs.length === 1 ? [res(rs[0], x)] : rs.map((t, k) => res(t, x[k]));
    } catch (e) {
      if (!(e instanceof WebAssembly.RuntimeError)) { emit(JSON.stringify({id: m.id, engine, error: 'case: ' + String(e)})); throw e; }
      trapped = 1;
    }
    let win = '', chg = [], pages = 0;
    if (mem) {
      const u8 = new Uint8Array(mem.buffer);
      pages = u8.length / 65536;
      if (c.win) win = toHex(u8.subarray(c.win[0], c.win[0] + c.win[1].length / 2));
      if (m.writes || m.fresh) {
        const lo = c.win ? c.win[0] : 0, hi = c.win ? lo + c.win[1].length / 2 : 0;
        const w32 = new Uint32Array(mem.buffer);
        for (let k = 0; k < w32.length; k++) {
          if (w32[k] === 0) continue;
          for (let b = 4 * k; b < 4 * k + 4; b++) if (u8[b] !== 0 && (b < lo || b >= hi)) chg.push([b, u8[b]]);
        }
      }
    }
    const g = globals.map((j) => res(m.lean.globals[j][0], ex['g' + j] ? ex['g' + j].value : 0));
    out.push([trapped, r, win, chg, pages, g]);
  }
  emit(JSON.stringify({id: m.id, engine, out}));
}
