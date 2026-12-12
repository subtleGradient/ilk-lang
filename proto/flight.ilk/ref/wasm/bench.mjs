// bench.mjs: the WebAssembly encoder against React's own, in the same engine (Node's V8). Run from ref/react's folder
// conditions (react-server) and production mode, as conform runs React:
//
//   NODE_ENV=production node --conditions=react-server ref/wasm/bench.mjs all [--quick] [--out FILE]
//
// Every (encoder, workload) pair runs in a fresh child process, so the JIT and the heap of one don't help another and the
// peak RSS is the pair's own. Per pair: the encoder is warmed up, then timed until 1.5 s have passed (at least 5 runs);
// the median run gives values/s (JavaScript values encoded: every node of the tree), MB/s of output, and the time to the
// first byte (first chunk handed out, from the call). Peak memory is VmHWM after the runs minus VmHWM after building the
// workload and loading the encoder. Before timing, each child checks that its bytes equal React's for that workload.
//
// Encoders:  react      renderToReadableStream (react-server-dom-webpack/server.edge), the stream read to its end
//            wasm       js/flight.mjs `chunks(value, 16384)`: the arena built in JS, then the module, 16 KiB pieces
//            wasm-arena the module alone on a prebuilt arena (`encodeArena`): what the machine code costs by itself
// FLIGHT_WASM_FILE=PATH runs another module (an A/B of one change: ref/wasm/ab/).
import {spawnSync} from 'node:child_process';
import {readFileSync, writeFileSync, statSync} from 'node:fs';
import {gzipSync, brotliCompressSync} from 'node:zlib';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
import {load, writeArena} from '../../js/flight.mjs';

const HERE = fileURLToPath(new URL('.', import.meta.url));

// ------------------------------------------------------------------------------------------------- workloads
function rng(seed) {
  let s = seed >>> 0;
  return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
}
const WORDS = 'the of and to in is it you that he was for on are with as his they be at one have this from or had by hot word but what some we can out other were all there when up use your how said an each she which do their time if will way about many then them write would like so these her long make thing see him two has look more day could go come did number sound no most people my over know water than call first who may down side been now find'.split(' ');
function words(r, n) {
  let s = '';
  for (let i = 0; i < n; i++) s += (i ? ' ' : '') + WORDS[Math.floor(r() * WORDS.length)];
  return s;
}
export const WORKLOADS = {
  // a page of server data: product cards, the shape an RSC payload carries most
  products() {
    const r = rng(1);
    return Array.from({length: 2000}, (_, i) => ({
      id: i + 1,
      sku: 'SKU-' + (100000 + i),
      name: words(r, 3).replace(/^./, (c) => c.toUpperCase()),
      price: Math.round(r() * 100000) / 100,
      rating: Math.round(r() * 50) / 10,
      inStock: r() < 0.8,
      tags: Array.from({length: Math.floor(r() * 4)}, () => WORDS[Math.floor(r() * WORDS.length)]),
      description: words(r, 12 + Math.floor(r() * 30)) + (r() < 0.1 ? ' "quoted"\n' : '.'),
      seller: {name: words(r, 2), id: Math.floor(r() * 1e6), verified: r() < 0.5, href: '/sellers/' + Math.floor(r() * 1e6)},
      updated: new Date(1.7e12 + Math.floor(r() * 1e10)).toISOString(),
      discount: r() < 0.2 ? Math.round(r() * 50) / 100 : null,
    }));
  },
  // numbers with full precision: where the formatter decides the speed
  doubles() {
    const r = rng(2);
    return Array.from({length: 100000}, () => (r() - 0.5) * 10 ** Math.floor(r() * 20 - 10));
  },
  ints() {
    const r = rng(3);
    return Array.from({length: 100000}, () => Math.floor(r() * 2 ** 40) - 2 ** 39);
  },
  // short strings full of what must be escaped: quotes, backslashes, controls, non-ASCII, lone surrogates
  escapes() {
    const r = rng(4);
    const parts = ['"', '\\', '\n', '\t', '\u0001', 'é', '€', '😀', '\ud800', '<a href="x">', 'plain text ', '$'];
    return Array.from({length: 20000}, () => Array.from({length: 8}, () => parts[Math.floor(r() * parts.length)]).join(''));
  },
  // long strings: every one is a text row
  text() {
    const r = rng(5);
    return Array.from({length: 200}, () => words(r, 1200));
  },
  // ASCII strings of medium length that need no escape: where a vector scan pays
  prose() {
    const r = rng(6);
    return Array.from({length: 20000}, () => words(r, 40));
  },
  // nesting: many 60-deep chains
  deep() {
    return Array.from({length: 2000}, (_, i) => {
      let v = i;
      for (let d = 0; d < 60; d++) v = d % 2 ? [v] : {k: v};
      return v;
    });
  },
  // one wide object
  wide() {
    const r = rng(8);
    const o = {};
    for (let i = 0; i < 20000; i++) o['key_' + i.toString(36)] = r() < 0.5 ? i : words(r, 2);
    return o;
  },
};

function countValues(v) {
  if (Array.isArray(v)) return 1 + v.reduce((a, x) => a + countValues(x), 0);
  if (v && typeof v === 'object') return 1 + Object.values(v).reduce((a, x) => a + countValues(x), 0);
  return 1;
}

// ------------------------------------------------------------------------------------------------- encoders
async function encoders() {
  const req = createRequire(new URL('../react/package.json', import.meta.url));
  const server = await import(req.resolve('react-server-dom-webpack/server.edge'));
  const enc = await load(process.env.FLIGHT_WASM_FILE ? new URL(process.env.FLIGHT_WASM_FILE, `file://${process.cwd()}/`) : undefined);
  return {
    async react(value, onFirst) {
      const s = server.renderToReadableStream(value, {}, {onError: (e) => { throw e; }});
      const parts = [];
      let first = true;
      for await (const c of s) {
        if (first) { onFirst(); first = false; }
        parts.push(c);
      }
      return parts;
    },
    async wasm(value, onFirst) {
      const parts = [];
      let first = true;
      for (const c of enc.chunks(value, 16384)) {
        if (first) { onFirst(); first = false; }
        parts.push(c);
      }
      return parts;
    },
    async 'wasm-arena'(value, onFirst, arena) {
      const out = enc.encodeArena(arena);
      onFirst();
      return [out];
    },
  };
}

function hwm() {
  const m = /VmHWM:\s+(\d+) kB/.exec(readFileSync('/proc/self/status', 'utf8'));
  return m ? Number(m[1]) * 1024 : 0;
}
const join = (parts) => Buffer.concat(parts.map((p) => Buffer.from(p.buffer, p.byteOffset, p.byteLength)));

async function child(name, wl, quick) {
  const value = WORKLOADS[wl]();
  const values = countValues(value);
  const arena = writeArena(value);
  const E = await encoders();
  const want = join(await E.react(value, () => {}));
  const got = join(await E[name](value, () => {}, arena));
  if (!want.equals(got)) throw new Error(`${name} ${wl}: bytes differ from React's`);
  for (let i = 0; i < (quick ? 2 : 5); i++) await E[name](value, () => {}, arena);
  if (global.gc) global.gc();
  const base = hwm();
  const runs = [];
  const budget = quick ? 300 : 1500;
  const t0 = performance.now();
  while (runs.length < 5 || performance.now() - t0 < budget) {
    let first = 0;
    const s = performance.now();
    await E[name](value, () => { first = performance.now() - s; }, arena);
    runs.push([performance.now() - s, first]);
    if (runs.length >= 2000) break;
  }
  runs.sort((a, b) => a[0] - b[0]);
  const [ms, ttfb] = runs[runs.length >> 1];
  return {encoder: name, workload: wl, values, bytes: want.length, runs: runs.length, ms: +ms.toFixed(3),
          ttfb_ms: +ttfb.toFixed(3), values_per_s: Math.round(values / ms * 1000), mb_per_s: +(want.length / ms / 1000).toFixed(1),
          peak_rss_added_kb: Math.round((hwm() - base) / 1024)};
}

function sizes() {
  const req = createRequire(new URL('../react/package.json', import.meta.url));
  const wasm = readFileSync(new URL('../../bin/wasm32/encode.wasm', import.meta.url));
  const js = readFileSync(new URL('../../js/flight.mjs', import.meta.url));
  const nm = fileURLToPath(new URL('../react/node_modules/', import.meta.url));
  const reactFiles = ['react-server-dom-webpack/cjs/react-server-dom-webpack-server.edge.production.js',
                      'react/cjs/react.react-server.production.js'].map((f) => nm + f);
  const sz = (b) => ({bytes: b.length, gzip: gzipSync(b, {level: 9}).length, brotli: brotliCompressSync(b).length});
  return {wasm: sz(wasm), 'wasm+js': sz(Buffer.concat([wasm, js])), js: sz(js),
          react: sz(Buffer.concat(reactFiles.map((f) => { try { return readFileSync(f); } catch { return Buffer.alloc(0); } }))),
          react_files: reactFiles.map((f) => f.split('node_modules/')[1] + (statSync(f, {throwIfNoEntry: false}) ? '' : ' (missing)'))};
}

const [mode, ...rest] = process.argv.slice(2);
if (mode === 'child') {
  const r = await child(rest[0], rest[1], rest.includes('--quick'));
  process.stdout.write(JSON.stringify(r) + '\n');
} else if (mode === 'all') {
  const quick = rest.includes('--quick');
  const only = rest.find((a) => a.startsWith('--only='))?.slice(7).split(',');
  const out = rest.includes('--out') ? rest[rest.indexOf('--out') + 1] : null;
  const rows = [];
  for (const wl of Object.keys(WORKLOADS).filter((w) => !only || only.includes(w))) {
    for (const name of ['react', 'wasm', 'wasm-arena']) {
      const p = spawnSync(process.execPath, ['--expose-gc', ...process.execArgv, fileURLToPath(import.meta.url), 'child', name, wl,
        ...(quick ? ['--quick'] : [])], {encoding: 'utf8', env: process.env});
      if (p.status) { process.stderr.write(p.stderr); process.exit(1); }
      const r = JSON.parse(p.stdout);
      rows.push(r);
      console.log(`${wl.padEnd(9)} ${name.padEnd(10)} ${String(r.values_per_s).padStart(11)} values/s ${String(r.mb_per_s).padStart(7)} MB/s  ttfb ${String(r.ttfb_ms).padStart(8)} ms  rss +${r.peak_rss_added_kb} kB  (${r.bytes} B, ${r.runs} runs)`);
    }
  }
  const res = {date: new Date().toISOString(), node: process.version, react: '19.3.0-canary-b5cdbc46-20261210',
               cells: {'encode/wasm': process.env.FLIGHT_WASM_ID || null}, sizes: sizes(), rows};
  console.log(JSON.stringify(res.sizes));
  if (out) writeFileSync(out, JSON.stringify(res, null, 1) + '\n');
} else {
  console.error('usage: bench.mjs all [--quick] [--only=a,b] [--out FILE]');
  process.exit(2);
}
