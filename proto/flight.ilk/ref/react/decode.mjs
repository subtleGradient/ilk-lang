// decode.mjs: React's own Flight client over encoder outputs. Run without the react-server condition, production:
//   NODE_ENV=production node decode.mjs < pairs.txt > report.json
// Each input line: `<arena base64> <output base64> [piece]`. The output is fed to createFromReadableStream (client.edge)
// in pieces of `piece` bytes (default: whole), decoded, and compared with the arena's value after `clientView`: what
// the round-trip law says the client gives back. Prints one JSON report: counts and the first mismatches.
import {createInterface} from 'node:readline';
import {readArena} from './arena.mjs';

const client = await import('react-server-dom-webpack/client.edge');
const manifest = {serverConsumerManifest: {moduleMap: {}, serverModuleMap: null, moduleLoading: null}};

// The round-trip law (laws/roundtrip.ilk.lean): the client gives back the value, except that an object member whose
// value is undefined is absent (JSON.parse's reviver deletes it) and an own `__proto__` member is dropped.
export function clientView(v) {
  if (Array.isArray(v)) return v.map(clientView);
  if (v !== null && typeof v === 'object') {
    const o = {};
    for (const k of Object.keys(v)) {
      if (k === '__proto__' || v[k] === undefined) continue;
      o[k] = clientView(v[k]);
    }
    return o;
  }
  return v;
}

function same(a, b, path) {
  if (Array.isArray(a)) {
    if (!Array.isArray(b) || a.length !== b.length) return path + ': array';
    for (let i = 0; i < a.length; i++) {
      if (!(i in b)) return path + '/' + i + ': hole';
      const r = same(a[i], b[i], path + '/' + i);
      if (r) return r;
    }
    return null;
  }
  if (a !== null && typeof a === 'object') {
    if (b === null || typeof b !== 'object' || Array.isArray(b)) return path + ': object';
    if (Object.getPrototypeOf(b) !== Object.prototype) return path + ': prototype';
    const ka = Object.keys(a);
    const kb = Object.keys(b);
    if (ka.join('\u0000') !== kb.join('\u0000')) return path + ': keys ' + JSON.stringify(ka) + ' vs ' + JSON.stringify(kb);
    for (const k of ka) {
      const r = same(a[k], b[k], path + '/' + k);
      if (r) return r;
    }
    return null;
  }
  return Object.is(a, b) ? null : path + ': ' + String(a) + ' vs ' + String(b);
}

async function decode(bytes, piece) {
  const stream = new ReadableStream({
    start(c) {
      const p = piece > 0 ? piece : bytes.length || 1;
      for (let i = 0; i < bytes.length; i += p) c.enqueue(bytes.subarray(i, Math.min(bytes.length, i + p)));
      c.close();
    },
  });
  return await client.createFromReadableStream(stream, manifest);
}

const rl = createInterface({input: process.stdin, crlfDelay: Infinity});
let n = 0;
let ok = 0;
const bad = [];
for await (const line of rl) {
  if (!line) continue;
  const [a64, o64, p] = line.split(' ');
  n++;
  const want = clientView(readArena(new Uint8Array(Buffer.from(a64, 'base64'))));
  let r;
  try {
    const got = await decode(new Uint8Array(Buffer.from(o64, 'base64')), +(p || 0));
    r = same(want, got, '');
  } catch (e) {
    r = 'threw: ' + e.message;
  }
  if (r === null) ok++;
  else if (bad.length < 20) bad.push({line: n, why: r, arena: a64.slice(0, 200)});
}
process.stdout.write(JSON.stringify({decoded: n, equal: ok, mismatches: bad}, null, 1) + '\n');
