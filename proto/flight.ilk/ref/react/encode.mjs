// encode.mjs: React's own Flight encoder over arenas. Run with the react-server condition, production:
//   NODE_ENV=production node --conditions=react-server encode.mjs [node|edge] < arenas.b64 > outputs.b64
// One base64 arena per input line; one base64 output per output line, the bytes React wrote for that value, whole
// (every chunk the stream gave, concatenated). `node`: renderToPipeableStream (server.node); `edge`:
// renderToReadableStream (server.edge). The value is built by readArena (arena.mjs) and passed as the root model.
import {createInterface} from 'node:readline';
import {Writable} from 'node:stream';
import {readArena} from './arena.mjs';

const which = process.argv[2] || 'node';
const server = await import(
  which === 'edge' ? 'react-server-dom-webpack/server.edge' : 'react-server-dom-webpack/server.node'
);

function renderNode(value) {
  return new Promise((resolve, reject) => {
    const parts = [];
    const sink = new Writable({
      write(chunk, _enc, cb) {
        parts.push(Buffer.from(chunk));
        cb();
      },
      final(cb) {
        resolve(Buffer.concat(parts));
        cb();
      },
    });
    sink.on('error', reject);
    const {pipe} = server.renderToPipeableStream(value, {}, {onError: reject});
    pipe(sink);
  });
}

async function renderEdge(value) {
  const stream = server.renderToReadableStream(value, {}, {onError: e => { throw e; }});
  const parts = [];
  for await (const c of stream) parts.push(Buffer.from(c));
  return Buffer.concat(parts);
}

const render = which === 'edge' ? renderEdge : renderNode;
const rl = createInterface({input: process.stdin, crlfDelay: Infinity});
let out = [];
for await (const line of rl) {
  if (!line) continue;
  const value = readArena(new Uint8Array(Buffer.from(line, 'base64')));
  const bytes = await render(value);
  out.push(bytes.toString('base64'));
  if (out.length >= 256) {
    process.stdout.write(out.join('\n') + '\n');
    out = [];
  }
}
if (out.length) process.stdout.write(out.join('\n') + '\n');
