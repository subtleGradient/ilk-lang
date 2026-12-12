// Server: tailcat serve --allow=... exec -- node tailcat.mjs serve ...
// Client: feed the authenticated server address on stdin, not in shell history.
import assert from 'node:assert/strict';
import {spawn} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {createInterface} from 'node:readline';
import {expose, peer} from './peer.mjs';

const [role, key] = process.argv.slice(2);
const never = new Promise(() => {});

function connect(input, output, root) {
  const link = peer(line => output.write(line), root);
  const lines = createInterface({input});
  lines.on('line', link.receive);
  lines.on('close', link.drop);
  input.on('error', link.drop);
  output.on('error', link.drop);
  return link;
}

if (role === 'serve') {
  if (!/^nodekey:[0-9a-f]{64}$/.test(key) || key !== process.env.TAILCAT_PEER_KEY)
    throw Error('untrusted client');
  let count = 0;
  const gate = Promise.withResolvers();
  const link = connect(process.stdin, process.stdout, expose({
    echo: x => x,
    open: () => ({
      counter: expose({add: n => count += n}),
      later: gate.promise,
      failed: Promise.reject(Error('private detail')),
      items: (async function* () {
        yield 'one';
        yield await gate.promise;
      })(),
    }),
    async resume() {
      const other = await link.remote;
      gate.resolve(await other.call('double', count));
      return link.liveCount();
    },
    hang: () => ({later: never, items: (async function* () { yield await never; })()}),
    disconnect: () => process.exit(0), // end this exec child with a call in flight
  }));
} else if (role === 'call' && key) {
  const addr = readFileSync(0, 'utf8').trim();
  if (!addr || addr.startsWith('-')) throw Error('missing address');
  const child = spawn('tailcat', [`--key=${key}`, addr], {stdio: ['pipe','pipe','ignore']});
  child.on('error', () => { throw Error('tailcat failed to start'); });
  const timer = setTimeout(() => child.kill(), 30000);
  try {
    const link = connect(child.stdout, child.stdin, expose({double: n => n * 2}));
    const api = await link.remote;
    const payload = ['$@1', '$h2', undefined, -0, NaN, Infinity, '🌍\n$1'.repeat(500)];
    assert.deepEqual(await api.call('echo', payload), payload);
    await assert.rejects(api.call('constructor'), /remote failure/);
    const {counter, later, failed, items} = await api.call('open');
    assert.equal(await counter.call('add', 3), 3);
    assert.equal(await counter.call('add', 4), 7);
    assert.deepEqual(await items.next(), {value:'one', done:false});
    await assert.rejects(failed, /remote failure/);
    counter.release();
    await assert.rejects(counter.call('add', 1), /released/);
    assert.equal(await api.call('resume'), 1); // only root remains on server
    assert.equal(await later, 14);
    assert.deepEqual(await items.next(), {value:14, done:false});
    assert.equal((await items.next()).done, true);
    console.log('sampled: Wasm round trip, live counter 3 → 7, release, reverse call → 14, promise ±, iterator [one,14]');
    const pending = await api.call('hang');
    const blocked = [pending.later, pending.items.next(), api.call('disconnect')];
    await Promise.all(blocked.map(p => assert.rejects(p, /disconnected/)));
    await assert.rejects(api.call('resume'), /disconnected/);
    console.log('sampled: EOF rejected promise, next, in-flight and subsequent calls; no implementation proof');
  } finally {
    clearTimeout(timer);
    child.kill();
  }
} else throw Error('expected serve PUBLIC_KEY or call KEY_NAME');
