// flight.mjs: React Flight's encoder (the basic subset) in WebAssembly machine code, from JavaScript. No dependencies.
//
//   const enc = await load()                      // or load(bytes | URL | Response | WebAssembly.Module)
//   enc.encode(value)          -> Uint8Array      the bytes React's renderToReadableStream writes for `value`
//   enc.chunks(value, size)    -> Iterator         the same bytes in pieces of at least `size` bytes (the last may be less)
//   enc.stream(value, {size})  -> ReadableStream   the same pieces as a web stream
//   enc.encodeArena(arena)     -> Uint8Array      for an arena you built yourself (it must be well-formed)
//   writeArena(value)          -> Uint8Array      the input arena of `value` (../README.md, "The input arena")
//
// `value` is the basic subset: null, booleans, undefined, numbers, strings (lone surrogates kept), arrays and plain
// objects, nested at most 64 deep, each array and object met once (no cycles, nothing shared). Anything else throws a
// TypeError, because React
// would write rows this encoder doesn't write (Date, Map, promises, elements, ...). The module (encode.wasm) is the one
// built from impl/wasm/encode.ilk.wasm.htm by `ilk wasm`; its interface is described at the top of impl/wasm/encode.wat.

const MAGIC = 0x31544c46;
const MAX_DEPTH = 64;
const DEFAULT_CHUNK = 16384;
const SHORT = 32;                       // below this many UTF-16 units a string is encoded by a JS loop (bench.mjs)

// ------------------------------------------------------------------------------------------------- the arena
const f64 = new Float64Array(1);
const f64w = new Uint32Array(f64.buffer);
const utf8 = new TextEncoder();

class ArenaWriter {
  constructor() {
    this.nodes = new Uint32Array(1024);   // 4 words per node: tag, a, b low, b high
    this.n = 0;
    this.heap = new Uint8Array(4096);
    this.h = 0;
    this.keys = new Map();               // key -> heap offset and length, so repeated keys are stored once
    this.seen = new Set();               // containers met so far: React refers to a second meeting, which this subset can't
  }
  node(tag, a, lo, hi) {
    if (this.n * 4 + 4 > this.nodes.length) {
      const t = new Uint32Array(this.nodes.length * 2);
      t.set(this.nodes);
      this.nodes = t;
    }
    const i = this.n++ * 4;
    this.nodes[i] = tag;
    this.nodes[i + 1] = a;
    this.nodes[i + 2] = lo;
    this.nodes[i + 3] = hi;
  }
  room(k) {
    if (this.h + k <= this.heap.length) return;
    let m = this.heap.length * 2;
    while (m < this.h + k) m *= 2;
    const t = new Uint8Array(m);
    t.set(this.heap.subarray(0, this.h));
    this.heap = t;
  }
  string(s) {                            // writes its WTF-8 bytes at the heap's end; returns their length
    const off = this.h;
    const n = s.length;
    this.room(n * 3);
    const heap = this.heap;
    let h = off;
    if (n < SHORT) {                     // short strings: a loop beats encodeInto's call; ASCII is one byte each
      let i = 0;
      for (; i < n; i++) {
        const c = s.charCodeAt(i);
        if (c >= 0x80) break;
        heap[h++] = c;
      }
      if (i === n) {
        this.h = h;
        return n;
      }
      h = off;
    }
    if (s.isWellFormed()) h += utf8.encodeInto(s, heap.subarray(h)).written;
    else {
      for (let i = 0; i < n; i++) {     // WTF-8: a lone surrogate keeps its 3-byte form
        let c = s.charCodeAt(i);
        if (c >= 0xd800 && c <= 0xdbff && i + 1 < n) {
          const lo = s.charCodeAt(i + 1);
          if (lo >= 0xdc00 && lo <= 0xdfff) {
            c = 0x10000 + ((c - 0xd800) << 10) + (lo - 0xdc00);
            i++;
          }
        }
        if (c < 0x80) heap[h++] = c;
        else if (c < 0x800) { heap[h++] = 0xc0 | (c >> 6); heap[h++] = 0x80 | (c & 0x3f); }
        else if (c < 0x10000) { heap[h++] = 0xe0 | (c >> 12); heap[h++] = 0x80 | ((c >> 6) & 0x3f); heap[h++] = 0x80 | (c & 0x3f); }
        else {
          heap[h++] = 0xf0 | (c >> 18); heap[h++] = 0x80 | ((c >> 12) & 0x3f);
          heap[h++] = 0x80 | ((c >> 6) & 0x3f); heap[h++] = 0x80 | (c & 0x3f);
        }
      }
    }
    this.h = h;
    return h - off;
  }
  value(x, depth) {
    switch (typeof x) {
      case 'object':
        if (x === null) return this.node(0, 0, 0, 0);
        if (depth >= MAX_DEPTH) throw new TypeError('flight: nested deeper than 64');
        if (this.seen.has(x)) throw new TypeError('flight: the same array or object twice (React writes a reference; outside the basic subset)');
        this.seen.add(x);
        if (Array.isArray(x)) {
          const len = x.length;
          this.node(5, len, 0, 0);
          for (let i = 0; i < len; i++) this.value(x[i], depth + 1);
          return;
        }
        {
          // React too refuses classes and null prototypes ("Only plain objects ... can be passed")
          if (Object.getPrototypeOf(x) !== Object.prototype) throw new TypeError('flight: not a plain object');
          const keys = Object.keys(x);
          this.node(6, keys.length, 0, 0);
          for (let i = 0; i < keys.length; i++) {
            const k = keys[i];
            let e = this.keys.get(k);
            if (e === undefined) {
              const off = this.h;
              e = [off, this.string(k)];
              this.keys.set(k, e);
            }
            this.node(8, e[1], e[0], 0);
            this.value(x[k], depth + 1);
          }
          return;
        }
      case 'boolean':
        return this.node(x ? 2 : 1, 0, 0, 0);
      case 'undefined':
        return this.node(7, 0, 0, 0);
      case 'number':
        f64[0] = x;
        return this.node(3, 0, f64w[0], f64w[1]);
      case 'string': {
        const off = this.h;
        const len = this.string(x);
        return this.node(4, len, off, 0);
      }
      default:
        throw new TypeError('flight: outside the basic subset: ' + typeof x);
    }
  }
  size() {
    return 16 + 16 * this.n + this.h;
  }
  writeTo(u8, at) {                     // the arena at u8[at ...]
    const w = new Uint32Array(u8.buffer, u8.byteOffset + at, 4 + 4 * this.n);   // `at` is 16-aligned
    w[0] = MAGIC;
    w[1] = this.n;
    w[2] = this.h;
    w[3] = 0;
    w.set(this.nodes.subarray(0, 4 * this.n), 4);
    u8.set(this.heap.subarray(0, this.h), at + 16 + 16 * this.n);
  }
}

export function writeArena(value) {
  const w = new ArenaWriter();
  w.value(value, 0);
  const out = new Uint8Array(w.size());
  w.writeTo(out, 0);
  return out;
}

// ------------------------------------------------------------------------------------------------- the encoder
class Encoder {
  constructor(instance) {
    this.x = instance.exports;
    this.busy = false;                   // one encode at a time: the module holds one arena and one output
  }
  begin(size, write, chunk) {
    const x = this.x;
    if (this.busy) throw new Error('flight: this encoder is still streaming another value; load() another one');
    this.busy = true;
    const at = x.prepare(size);
    write(new Uint8Array(x.memory.buffer), at);
    if (x.start(chunk) !== 0) { this.busy = false; throw new TypeError('flight: not an arena'); }
  }
  *pieces() {
    const x = this.x;
    try {
      for (;;) {
        const n = x.next();
        if (n === 0) return;
        yield new Uint8Array(x.memory.buffer, x.out(), n).slice();
      }
    } finally {
      this.busy = false;
    }
  }
  *chunks(value, chunk = DEFAULT_CHUNK) {
    const w = new ArenaWriter();
    w.value(value, 0);
    this.begin(w.size(), (u8, at) => w.writeTo(u8, at), chunk);
    yield* this.pieces();
  }
  encode(value) {
    const w = new ArenaWriter();
    w.value(value, 0);
    this.begin(w.size(), (u8, at) => w.writeTo(u8, at), 0x7fffffff);
    return this.whole();
  }
  encodeArena(arena) {
    this.begin(arena.length, (u8, at) => u8.set(arena, at), 0x7fffffff);
    return this.whole();
  }
  whole() {
    const x = this.x;
    try {
      const n = x.next();                // with chunk 2^31 - 1, one call writes everything
      const out = new Uint8Array(x.memory.buffer, x.out(), n).slice();
      if (x.next() !== 0) throw new Error('flight: more than one piece');
      return out;
    } finally {
      this.busy = false;
    }
  }
  stream(value, {size = DEFAULT_CHUNK} = {}) {
    const it = this.chunks(value, size);
    return new ReadableStream({
      pull(c) {
        const r = it.next();
        if (r.done) c.close();
        else c.enqueue(r.value);
      },
    }, {highWaterMark: 0});
  }
}

export async function load(source) {
  if (source === undefined) source = new URL('../bin/wasm32/encode.wasm', import.meta.url);
  let module;
  if (source instanceof WebAssembly.Module) module = source;
  else if (source instanceof URL || typeof source === 'string') {
    const url = new URL(source, import.meta.url);
    if (url.protocol === 'file:') {
      const {readFile} = await import('node:fs/promises');
      module = await WebAssembly.compile(await readFile(url));
    } else module = await WebAssembly.compileStreaming(fetch(url));
  } else if (typeof Response !== 'undefined' && source instanceof Response) module = await WebAssembly.compileStreaming(source);
  else module = await WebAssembly.compile(source);
  return new Encoder(await WebAssembly.instantiate(module, {}));
}
