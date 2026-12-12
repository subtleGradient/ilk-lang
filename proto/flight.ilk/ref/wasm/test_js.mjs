// test_js.mjs: the JavaScript host (js/flight.mjs) on what conform's values don't reach: JavaScript shapes the arena
// can't show (holes, symbol keys, getters, non-enumerable members), compared with React's own bytes, and the values it
// must refuse rather than write what React wouldn't (null prototypes among them: React throws for those too). Run from ref/react, as React needs:
//   NODE_ENV=production node --conditions=react-server ../wasm/test_js.mjs
import {createRequire} from 'node:module';
import {load} from '../../js/flight.mjs';

const req = createRequire(new URL('../react/package.json', import.meta.url));
const server = await import(req.resolve('react-server-dom-webpack/server.edge'));
async function react(v) {
  const parts = [];
  for await (const c of server.renderToReadableStream(v, {}, {onError: (e) => { throw e; }})) parts.push(Buffer.from(c));
  return Buffer.concat(parts);
}
const enc = await load();
let bad = 0;
const ok = (c, msg) => { if (!c) { bad++; console.log('FAIL', msg); } else console.log('ok  ', msg); };

const nullProto = Object.assign(Object.create(null), {a: 1, b: 'x'});
const withSymbol = {a: 1, [Symbol('s')]: 2};
const withGetter = {get g() { return 7; }, h: 2};
const hidden = Object.defineProperty({a: 1}, 'b', {value: 2, enumerable: false});
// eslint-disable-next-line no-sparse-arrays
const holes = [1, , 3];
const keyed = {b: 1, 2: 'two', a: 3, 1: 'one'};
for (const [name, v] of Object.entries({withSymbol, withGetter, hidden, holes, keyed,
  emptyKey: {'': 0}, protoKey: JSON.parse('{"__proto__": 5, "x": 1}'), negZeroKey: {'-0': -0},
  big: 'é'.repeat(2000), deep: Array.from({length: 63}).reduce((a) => [a], 0)})) {
  const a = Buffer.from(enc.encode(v));
  const b = await react(v);
  ok(a.equals(b), `${name}: ${a.length} bytes, React ${b.length}` + (a.equals(b) ? '' : `\n  ours  ${a.toString().slice(0, 120)}\n  react ${b.toString().slice(0, 120)}`));
}
const shared = {x: 1};
const cyclic = {};
cyclic.self = cyclic;
for (const [name, v] of Object.entries({nullProto, date: new Date(0), map: new Map(), set: new Set(), bigint: 1n, symbol: Symbol('x'),
  fn: () => 1, cls: new (class A {})(), shared: [shared, shared], cyclic, tooDeep: Array.from({length: 65}).reduce((a) => [a], 0),
  typed: new Uint8Array(2)})) {
  let threw = null;
  try { enc.encode(v); } catch (e) { threw = e; }
  ok(threw instanceof TypeError, `${name}: refused (${threw && threw.message})`);
}
// the encoder is free again after a refusal and after a stream left early
const it = enc.chunks(['a'.repeat(5000), 'b'], 1);
it.next();
it.return();
ok(Buffer.from(enc.encode([1])).toString() === '0:[1]\n', 'usable after a stream left early');
let busy = null;
const it2 = enc.chunks([1, 2], 1);
it2.next();
try { enc.encode(1); } catch (e) { busy = e; }
ok(busy !== null, 'a second encode while one streams is refused');
it2.return();
console.log(bad ? `${bad} failed` : 'all passed');
process.exit(bad ? 1 : 0);
