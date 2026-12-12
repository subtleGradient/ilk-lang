// numbers.mjs: the module's number text against V8's, on many binary64 values. React writes JSON.stringify(x) for every
// number but its four specials (README, "Numbers"), so V8's own Number::toString is the oracle here, in the engine that runs
// React. The specials and -0 follow serializeNumber.
//
//   node numbers.mjs COUNT [SEED]   -> one JSON line: counts per kind of value, and the first differences
import {load} from '../../js/flight.mjs';

const count = Number(process.argv[2] || 1e6);
let seed = BigInt(process.argv[3] || 1) | 1n;
const M64 = (1n << 64n) - 1n;
function rnd64() {                       // xorshift64*
  seed ^= seed >> 12n; seed ^= (seed << 25n) & M64; seed ^= seed >> 27n;
  return (seed * 0x2545f4914f6cdd1dn) & M64;
}
const rnd = (n) => Number(rnd64() % BigInt(n));
const buf = new DataView(new ArrayBuffer(8));
const bitsOf = (x) => { buf.setFloat64(0, x, true); return buf.getBigUint64(0, true); };
const ofBits = (b) => { buf.setBigUint64(0, b, true); return buf.getFloat64(0, true); };
function next(x, up) {                   // the neighbouring double
  let b = bitsOf(x);
  if (x === 0) return up ? 5e-324 : -5e-324;
  b += (x > 0) === up ? 1n : -1n;
  return ofBits(b);
}

const KINDS = ['bits', 'int', 'int53', 'short decimal', 'wide decimal', 'power of 10', 'power of 2', 'subnormal', 'boundary', 'uniform', 'normal bits'];
function draw(k) {
  switch (k) {
    case 0: return rnd64();
    case 1: return bitsOf(rnd(2001) - 1000);
    case 2: return bitsOf((rnd(2) ? -1 : 1) * rnd(2 ** 53));
    case 3: { const d = 1 + rnd(17); return bitsOf(Number(`${rnd(2) ? '-' : ''}${1 + rnd(10 ** Math.min(d, 15))}e${rnd(61) - 30}`)); }
    case 4: { const d = 1 + rnd(17); return bitsOf(Number(`${1 + rnd(10 ** Math.min(d, 15))}e${rnd(651) - 340}`)); }
    case 5: { let x = Number(`1e${rnd(632) - 323}`); for (let i = rnd(4); i > 0; i--) x = next(x, rnd(2) === 1); return bitsOf(x); }
    case 6: { let x = 2 ** (rnd(2098) - 1074); for (let i = rnd(3); i > 0; i--) x = next(x, rnd(2) === 1); return bitsOf(x) | (BigInt(rnd(2)) << 63n); }
    case 7: return (rnd64() & ((1n << 52n) - 1n)) | (BigInt(rnd(2)) << 63n);
    case 8: { let x = [1e21, 1e-7, 1e-6, 1e20, 1e22, 1e-5][rnd(6)] * [1, 1.5, 9.99, 1.2345, 9.999999999999999][rnd(5)];
              for (let i = rnd(3); i > 0; i--) x = next(x, rnd(2) === 1); return bitsOf(x); }
    case 9: return bitsOf((Number(rnd64() % 2000000000000n) / 1e6) - 1e6);
    default: return (BigInt(rnd(2)) << 63n) | (BigInt(1 + rnd(2046)) << 52n) | (rnd64() & ((1n << 52n) - 1n));
  }
}

function expect(b) {
  const x = ofBits(b);
  if (Number.isNaN(x)) return '"$NaN"';
  if (x === Infinity) return '"$Infinity"';
  if (x === -Infinity) return '"$-Infinity"';
  if (x === 0) return Object.is(x, -0) ? '"$-0"' : '0';
  return JSON.stringify(x);
}

const enc = await load();
const x = enc.x;
x.prepare(0);
const td = new TextDecoder();
const per = Object.fromEntries(KINDS.map((k) => [k, 0]));
const bad = [];
let diff = 0;
const t0 = performance.now();
for (let i = 0; i < count; i++) {
  const k = i % KINDS.length;
  const b = draw(k);
  const n = x.number(BigInt.asIntN(64, b));
  const got = td.decode(new Uint8Array(x.memory.buffer, x.out(), n));
  per[KINDS[k]]++;
  if (got !== expect(b)) {
    diff++;
    if (bad.length < 20) bad.push({bits: '0x' + b.toString(16), got, want: expect(b)});
  }
}
console.log(JSON.stringify({count, differ: diff, per, first: bad, seconds: +((performance.now() - t0) / 1000).toFixed(1), node: process.version}));
process.exit(diff ? 1 : 0);
