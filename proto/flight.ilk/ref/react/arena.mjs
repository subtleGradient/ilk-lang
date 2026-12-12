// arena.mjs: the input arena (../flight_ref.py docstring, ../../README.md) read into a JavaScript value, and a JS value
// written as an arena. No dependencies: this is the host side a JavaScript caller of a WebAssembly encoder would use.
//
//   readArena(bytes: Uint8Array) -> value      numbers from their bits, strings from WTF-8 (lone surrogates kept)
//   writeArena(value) -> Uint8Array            null, booleans, undefined, numbers, strings, arrays, plain objects

const MAGIC = 0x31544c46;
export const TAG = {NULL: 0, FALSE: 1, TRUE: 2, NUMBER: 3, STRING: 4, ARRAY: 5, OBJECT: 6, UNDEFINED: 7, KEY: 8};

export function wtf8Decode(b, off, len) {
  let s = '';
  const units = [];
  let i = off;
  const end = off + len;
  while (i < end) {
    const c = b[i];
    let cp;
    if (c < 0x80) {
      cp = c;
      i += 1;
    } else if (c < 0xe0) {
      cp = ((c & 0x1f) << 6) | (b[i + 1] & 0x3f);
      i += 2;
    } else if (c < 0xf0) {
      cp = ((c & 0x0f) << 12) | ((b[i + 1] & 0x3f) << 6) | (b[i + 2] & 0x3f);
      i += 3;
    } else {
      cp = ((c & 0x07) << 18) | ((b[i + 1] & 0x3f) << 12) | ((b[i + 2] & 0x3f) << 6) | (b[i + 3] & 0x3f);
      i += 4;
    }
    if (cp >= 0x10000) {
      cp -= 0x10000;
      units.push(0xd800 + (cp >> 10), 0xdc00 + (cp & 0x3ff));
    } else {
      units.push(cp);
    }
    if (units.length > 4096) {
      s += String.fromCharCode.apply(null, units);
      units.length = 0;
    }
  }
  return s + String.fromCharCode.apply(null, units);
}

export function wtf8Encode(s) {
  const out = [];
  for (let i = 0; i < s.length; i++) {
    let cp = s.charCodeAt(i);
    if (cp >= 0xd800 && cp <= 0xdbff && i + 1 < s.length) {
      const lo = s.charCodeAt(i + 1);
      if (lo >= 0xdc00 && lo <= 0xdfff) {
        cp = 0x10000 + ((cp - 0xd800) << 10) + (lo - 0xdc00);
        i++;
      }
    }
    if (cp < 0x80) out.push(cp);
    else if (cp < 0x800) out.push(0xc0 | (cp >> 6), 0x80 | (cp & 0x3f));
    else if (cp < 0x10000) out.push(0xe0 | (cp >> 12), 0x80 | ((cp >> 6) & 0x3f), 0x80 | (cp & 0x3f));
    else out.push(0xf0 | (cp >> 18), 0x80 | ((cp >> 12) & 0x3f), 0x80 | ((cp >> 6) & 0x3f), 0x80 | (cp & 0x3f));
  }
  return out;
}

export function readArena(bytes) {
  const dv = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  if (dv.getUint32(0, true) !== MAGIC) throw new Error('arena: bad magic');
  const n = dv.getUint32(4, true);
  const heap = 16 + 16 * n;
  let pos = 0;
  function str(at) {
    return wtf8Decode(bytes, heap + dv.getUint32(at + 8, true), dv.getUint32(at + 4, true));
  }
  function value() {
    const at = 16 + 16 * pos++;
    const tag = bytes[at];
    const a = dv.getUint32(at + 4, true);
    switch (tag) {
      case TAG.NULL: return null;
      case TAG.FALSE: return false;
      case TAG.TRUE: return true;
      case TAG.UNDEFINED: return undefined;
      case TAG.NUMBER: return dv.getFloat64(at + 8, true);
      case TAG.STRING: return str(at);
      case TAG.ARRAY: {
        const arr = new Array(a);
        for (let i = 0; i < a; i++) arr[i] = value();
        return arr;
      }
      case TAG.OBJECT: {
        const o = {};
        for (let i = 0; i < a; i++) {
          const kat = 16 + 16 * pos++;
          if (bytes[kat] !== TAG.KEY) throw new Error('arena: member without key');
          const k = str(kat);
          // defineProperty: an own `__proto__` key stays a key, as in JSON.parse.
          Object.defineProperty(o, k, {value: value(), enumerable: true, writable: true, configurable: true});
        }
        return o;
      }
      default:
        throw new Error('arena: bad tag ' + tag);
    }
  }
  const v = value();
  if (pos !== n) throw new Error('arena: trailing nodes');
  return v;
}

// writeArena: one pass over the value into growable typed arrays: nodes as u32 words (a number's bits through a
// Float64Array on the same buffer), the heap as bytes. A short ASCII string is copied a char at a time; others go
// through TextEncoder.encodeInto when well-formed (UTF-8 is WTF-8 then), else wtf8Encode. Keys are written once each.
const textEncoder = new TextEncoder();
export function writeArena(v) {
  let w = new Uint32Array(1024);
  let fw = new Float64Array(w.buffer);
  let nn = 0;
  let heap = new Uint8Array(1024);
  let hn = 0;
  const keyAt = new Map();
  function room(extra) {
    if (hn + extra <= heap.length) return;
    let n = heap.length * 2;
    while (n < hn + extra) n *= 2;
    const h = new Uint8Array(n);
    h.set(heap.subarray(0, hn));
    heap = h;
  }
  function str(s) {
    const len = s.length;
    room(len * 3);
    const off = hn;
    if (len < 64) {
      let i = 0;
      for (; i < len; i++) {
        const c = s.charCodeAt(i);
        if (c >= 0x80) break;
        heap[hn + i] = c;
      }
      if (i === len) {
        hn += len;
        return off;
      }
    }
    if (s.isWellFormed()) {
      hn += textEncoder.encodeInto(s, heap.subarray(off)).written;
    } else {
      const b = wtf8Encode(s);
      heap.set(b, off);
      hn += b.length;
    }
    return off;
  }
  function grow() {
    const w2 = new Uint32Array(w.length * 2);
    w2.set(w);
    w = w2;
    fw = new Float64Array(w.buffer);
  }
  function node(tag, a, lo) {
    if ((nn + 1) * 4 > w.length) grow();
    const at = nn * 4;
    w[at] = tag;
    w[at + 1] = a;
    w[at + 2] = lo;
    w[at + 3] = 0;
    nn++;
  }
  function walk(x) {
    if (typeof x === 'string') {
      const off = str(x);
      node(TAG.STRING, hn - off, off);
    } else if (typeof x === 'number') {
      if ((nn + 1) * 4 > w.length) grow();
      w[nn * 4] = TAG.NUMBER;
      w[nn * 4 + 1] = 0;
      fw[nn * 2 + 1] = x;
      nn++;
    } else if (x === null) node(TAG.NULL, 0, 0);
    else if (x === true) node(TAG.TRUE, 0, 0);
    else if (x === false) node(TAG.FALSE, 0, 0);
    else if (x === undefined) node(TAG.UNDEFINED, 0, 0);
    else if (Array.isArray(x)) {
      node(TAG.ARRAY, x.length, 0);
      for (let i = 0; i < x.length; i++) walk(x[i]);
    } else if (typeof x === 'object') {
      const keys = Object.keys(x);
      node(TAG.OBJECT, keys.length, 0);
      for (let i = 0; i < keys.length; i++) {
        const k = keys[i];
        let e = keyAt.get(k);
        if (e === undefined) {
          const off = str(k);
          e = (hn - off) * 4294967296 + off;
          keyAt.set(k, e);
        }
        node(TAG.KEY, Math.floor(e / 4294967296), e % 4294967296);
        walk(x[k]);
      }
    } else throw new Error('arena: unsupported ' + typeof x);
  }
  walk(v);
  const out = new Uint8Array(16 + nn * 16 + hn);
  const dv = new DataView(out.buffer);
  dv.setUint32(0, MAGIC, true);
  dv.setUint32(4, nn, true);
  dv.setUint32(8, hn, true);
  out.set(new Uint8Array(w.buffer, 0, nn * 16), 16);
  out.set(heap.subarray(0, hn), 16 + nn * 16);
  return out;
}
