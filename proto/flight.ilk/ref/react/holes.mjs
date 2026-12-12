// Emit closed Lean checks against actual production rows. No trace sorting.
import assert from 'node:assert/strict';
import {renderToReadableStream, decodeReply} from 'react-server-dom-webpack/server.edge';
import {encodeReply} from 'react-server-dom-webpack/client.edge';
import {load} from '../../js/flight.mjs';

const wasm = await load();
const inline = value => new TextDecoder().decode(wasm.encode(value)).slice(2, -1);
const args = ['hello', '$@1', {n: -0}, NaN, Infinity, 1e-7];
const reply = await encodeReply(args);
assert.equal(reply, inline(args));
assert.deepEqual(await decodeReply(reply, {}), args);

const root = '{"a":"$@1","b":"$2","c":"$3","d":"$@4","s":"$5"}';
const q = JSON.stringify;
// Bare stream strings use T even when short at b5cdbc46; use a model item.
const items = [1, ['$2']].map(x => q(inline(x))).join(',');
console.log(`open Flight.Holes
def valid := allowed ${q(root)} [
  ("1", .promise "7"), ("2", .sequence "x" [${items}] "C"),
  ("3", .sequence "X" [${items}] "C"),
  ("4", .promise ${q('E{"digest":"bad"}')}), ("5", .sequence "R" ["1"] "C")]`);
const orders = new Set();
for (const late of [false, true]) {
  const gate = Promise.withResolvers();
  async function* gen() {
    yield 1;
    if (late) gate.resolve(7);
    yield ['$2'];
  }
  const model = {
    a: late ? gate.promise : Promise.resolve(7),
    b: gen(), c: {[Symbol.asyncIterator]: gen},
    d: Promise.reject(Error('redacted')),
    s: new ReadableStream({start(c) { c.enqueue(1); c.close(); }}),
  };
  const text = await new Response(renderToReadableStream(model, {}, {onError: () => 'bad'})).text();
  assert(text.endsWith('\n'));
  orders.add(text);
  const rows = text.slice(0, -1).split('\n').map(line => {
    const i = line.indexOf(':');
    return `⟨${q(line.slice(0,i))},${q(line.slice(i+1))}⟩`;
  });
  const check = (rows, ok) => console.log(`example : valid [${rows}] = ${ok} := by decide +kernel`);
  check(rows, true);
  check(rows.slice(0,-1), false);
  check([...rows, rows.at(-1)], false);
  const i = rows.indexOf('⟨"2","1"⟩');
  const j = rows.indexOf('⟨"2","C"⟩');
  assert(i >= 0 && j > i);
  [rows[i], rows[j]] = [rows[j], rows[i]];
  check(rows, false);
}
assert.equal(orders.size, 2);
console.log('#eval "sampled: two React traces, six invalid variants and inline reply; draft laws"');
