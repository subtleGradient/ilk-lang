// impl.mjs: the WebAssembly encoder as conform's --impl command (ref/conform.py). One base64 arena per input line, one
// base64 output per output line.
//
//   node impl.mjs arena [WASM]    encodeArena: the module alone, on the very arena conform made
//   node impl.mjs value [WASM]    the whole JavaScript path: readArena (ref/react/arena.mjs) gives the value, then the
//                                 wrapper (js/flight.mjs) builds its own arena and streams it in pieces of 1, 7, 64,
//                                 4096 or 16384 bytes, by turns; the pieces are checked (each at least the size asked,
//                                 but the last) and joined
// A piece-size violation is reported on stderr and makes the output line `!`, which never equals the reference.
import {createInterface} from 'node:readline';
import {readArena} from '../react/arena.mjs';
import {load} from '../../js/flight.mjs';

const mode = process.argv[2] || 'arena';
const enc = await load(process.argv[3] ? new URL(process.argv[3], `file://${process.cwd()}/`) : undefined);
const SIZES = [1, 7, 64, 4096, 16384];
let k = 0;
let out = [];
const rl = createInterface({input: process.stdin, crlfDelay: Infinity});
for await (const line of rl) {
  if (!line) continue;
  const arena = new Uint8Array(Buffer.from(line, 'base64'));
  let bytes;
  if (mode === 'arena') bytes = enc.encodeArena(arena);
  else {
    const size = SIZES[k++ % SIZES.length];
    const parts = [...enc.chunks(readArena(arena), size)];
    if (parts.slice(0, -1).some((p) => p.length < size)) {
      process.stderr.write(`piece shorter than ${size}\n`);
      bytes = null;
    } else bytes = Buffer.concat(parts);
  }
  out.push(bytes ? Buffer.from(bytes).toString('base64') : '!');
  if (out.length >= 256) {
    process.stdout.write(out.join('\n') + '\n');
    out = [];
  }
}
if (out.length) process.stdout.write(out.join('\n') + '\n');
