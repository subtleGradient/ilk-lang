// Drive a delayed call across release and send another from a stale client
// that has the original root document but never saw the release.
import assert from 'node:assert/strict';
import {peer, expose} from '../demo/peer.mjs';

const gate = Promise.withResolvers();
let calls = 0;
const sent = [], replies = [];
const server = peer(line => replies.push(line), expose({
  run: () => { calls++; return gate.promise; },
}));
const root = replies.shift();
const client = peer(line => sent.push(line), null);
server.receive(sent.shift());
client.receive(root);
const handle = await client.remote;
const result = handle.call('run');
handle.release();
server.receive(sent.shift());
server.receive(sent.shift());
assert.equal(server.liveCount(), 0);
gate.resolve(42);
await new Promise(resolve => setImmediate(resolve));
client.receive(replies.shift());
assert.equal(await result, 42);

const stale = peer(line => sent.push(line), null);
sent.shift(); // no second root on the server
stale.receive(root);
const other = await stale.remote;
const rejected = other.call('run');
server.receive(sent.shift());
stale.receive(replies.shift());
await assert.rejects(rejected, /remote failure/);
assert.equal(calls, 1);
console.log('sampled: accepted call survived release, server rejected stale handle; draft lifetime law');
