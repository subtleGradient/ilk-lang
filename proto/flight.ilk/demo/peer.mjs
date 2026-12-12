// One trusted, ordered, duplex session. Each frame has its own Flight id space.
import {Buffer} from 'node:buffer';
import {load} from '../js/flight.mjs';

const wasm = await load();
const specials = new Map([
  ['$undefined', undefined], ['$NaN', NaN], ['$Infinity', Infinity],
  ['$-Infinity', -Infinity], ['$-0', -0],
]);

// Text rows are byte-counted, not line-delimited. Revive *values*, never keys.
function document(bytes) {
  const texts = new Map();
  let pos = 0;
  while (bytes[pos] !== 48) {
    const comma = bytes.indexOf(44, pos);
    const match = /^([a-f0-9]+):T([a-f0-9]+)$/.exec(bytes.toString('ascii', pos, comma));
    if (!match) throw Error('expected text row');
    pos = comma + 1;
    const end = pos + parseInt(match[2], 16);
    texts.set('$' + match[1], bytes.toString('utf8', pos, end));
    pos = end;
  }
  function revive(x) {
    if (x && typeof x === 'object') {
      for (const k of Object.keys(x)) x[k] = revive(x[k]);
    } else if (typeof x === 'string' && x.startsWith('$')) {
      if (x.startsWith('$$')) return x.slice(1);
      if (specials.has(x)) return specials.get(x);
      if (texts.has(x)) return texts.get(x);
      throw Error('unknown reference');
    }
    return x;
  }
  if (bytes[pos+1] !== 58) throw Error('expected model');
  return revive(JSON.parse(bytes.toString('utf8', pos+2)));
}

function deferred() {
  const d = Promise.withResolvers();
  d.promise.catch(() => {}); // may fail before user awaits a nested hole
  return d;
}

// A single consumer, eager producer. Preserve queued values before normal EOF.
function sequence() {
  const queue = [], waiting = [];
  let end;
  const stream = {
    [Symbol.asyncIterator]() { return this; },
    next() {
      if (queue.length) return Promise.resolve(queue.shift());
      if (end) return end.promise;
      const d = deferred();
      waiting.push(d);
      return d.promise;
    },
  };
  return {
    promise: stream,
    resolve(value) {
      const item = {value, done: false};
      if (waiting.length) waiting.shift().resolve(item);
      else queue.push(item);
    },
    finish(error) {
      end = deferred();
      if (error) end.reject(error);
      else end.resolve({done: true});
      for (const d of waiting.splice(0)) d.resolve(end.promise);
    },
  };
}

// Snapshot the explicit method table; the closures retain live state.
const exports = new WeakMap();
export function expose(methods) {
  const token = Object.freeze({});
  const table = new Map(Object.entries(methods));
  for (const fn of table.values()) if (typeof fn !== 'function') throw Error('expected method');
  exports.set(token, table);
  return token;
}

export function peer(write, root) {
  const live = new Map(), pending = new Map(), producing = new Set();
  const remote = deferred();
  pending.set('root', remote);
  let serial = 0, closed;
  const fresh = prefix => prefix + (++serial).toString(16);

  function drop() {
    if (closed) return;
    closed = Error('disconnected');
    live.clear();
    for (const d of pending.values()) {
      if (d.finish) d.finish(closed);
      else d.reject(closed);
    }
    pending.clear();
    for (const it of producing) Promise.resolve().then(() => it.return?.()).catch(() => {});
    producing.clear();
  }

  async function settle(id, value) {
    try { send('model', id, await value); }
    catch { send('error', id); }
  }

  async function pump(id, source) {
    let it;
    try {
      it = source[Symbol.asyncIterator]();
      producing.add(it);
      while (!closed) {
        const item = await it.next();
        if (item.done) break;
        send('model', id, item.value);
      }
      send('close', id);
    } catch {
      send('error', id);
    } finally {
      producing.delete(it);
    }
  }

  function send(op, id, value = undefined, target = null) {
    if (closed) return;
    const refs = [], later = [], seen = new Set();
    function lower(x, path) {
      if (!x || typeof x !== 'object') return x;
      if (exports.has(x)) {
        const key = fresh('h');
        refs.push([path, key]);
        later.push(() => live.set(key, exports.get(x)));
      } else if (x instanceof Promise || typeof x[Symbol.asyncIterator] === 'function') {
        const promise = x instanceof Promise;
        const key = fresh(promise ? 'p' : 's');
        refs.push([path, key]);
        later.push(() => promise ? settle(key, x) : pump(key, x));
      } else {
        if (seen.has(x) || path.length >= 62) throw Error('shared or deep model');
        seen.add(x);
        if (Array.isArray(x)) return x.map((v,i) => lower(v, [...path,i]));
        if (Object.getPrototypeOf(x) !== Object.prototype) throw Error('expected plain data');
        return Object.fromEntries(Object.keys(x).map(k => [k, lower(x[k], [...path,k])]));
      }
      return null;
    }
    const model = lower(value, []);
    const bytes = wasm.encode([op, id, target, model, refs]);
    write(Buffer.from(bytes).toString('base64') + '\n');
    for (const start of later) start();
  }

  function handle(key) {
    let released = false;
    return Object.freeze({
      async call(name, ...args) {
        if (closed || released) throw closed || Error('released');
        const id = fresh('c'), d = deferred();
        send('call', id, args, [key, name]);
        pending.set(id, d);
        return d.promise;
      },
      release() {
        if (!released) send('release', key);
        released = true;
      },
    });
  }

  function receive(line) {
    if (closed) return;
    const [op, id, target, model, refs] = document(Buffer.from(line, 'base64'));
    if (op === 'release') {
      live.delete(id);
      return;
    }
    const box = {model};
    for (const [path, key] of refs) {
      let parent = box, field = 'model';
      for (const part of path) {
        parent = parent[field];
        if (!Object.hasOwn(parent, part)) throw Error('bad path');
        field = part;
      }
      if (parent[field] !== null) throw Error('expected hole');
      if (key.startsWith('h')) parent[field] = handle(key);
      else {
        const d = key.startsWith('p') ? deferred() : sequence();
        pending.set(key, d);
        parent[field] = d.promise;
      }
    }
    if (op === 'call') {
      const [key, name] = target;
      const fn = live.get(key)?.get(name);
      if (!fn) return send('error', id);
      return settle(id, Promise.resolve().then(() => fn(...box.model)));
    }
    const d = pending.get(id);
    if (!d) throw Error('unknown slot');
    if (op === 'model') {
      d.resolve(box.model);
      if (d.finish) return;
    } else if (op === 'error') {
      const error = Error('remote failure');
      if (d.finish) d.finish(error);
      else d.reject(error);
    } else if (op === 'close' && d.finish) d.finish();
    else throw Error('invalid transition');
    pending.delete(id);
  }
  send('model', 'root', root);
  return {remote: remote.promise, receive, drop, liveCount: () => live.size};
}
