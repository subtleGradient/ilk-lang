// bench.mjs: React's own Flight encoder, timed. Run with the react-server condition, production:
//   NODE_ENV=production node --conditions=react-server bench.mjs < cases.jsonl > results.jsonl
// Each input line: {"name", "arena" (base64), "seconds"}. The value is built once by readArena (not timed); then
// renderToPipeableStream runs until its stream ends, repeatedly, for about `seconds` after a warm-up. Writes per case:
// encodes, ns total, output bytes per encode, the RSS high-water mark, and the time writeArena (arena.mjs) takes to
// turn the same JS value back into an arena (what a JS host would pay to use an arena encoder).
import {createInterface} from 'node:readline';
import {Writable} from 'node:stream';
import {readArena, writeArena} from './arena.mjs';

const server = await import('react-server-dom-webpack/server.node');

function render(value) {
  return new Promise((resolve, reject) => {
    let n = 0;
    const sink = new Writable({
      write(chunk, _enc, cb) {
        n += chunk.length;
        cb();
      },
      final(cb) {
        resolve(n);
        cb();
      },
    });
    sink.on('error', reject);
    server.renderToPipeableStream(value, {}, {onError: reject}).pipe(sink);
  });
}

async function timeIt(fn, seconds) {
  for (let i = 0; i < 3; i++) await fn();
  let reps = 0;
  const t0 = process.hrtime.bigint();
  const limit = BigInt(Math.round(seconds * 1e9));
  let t = t0;
  while (t - t0 < limit || reps < 3) {
    await fn();
    reps++;
    t = process.hrtime.bigint();
  }
  return {reps, ns: Number(t - t0)};
}

const rl = createInterface({input: process.stdin, crlfDelay: Infinity});
for await (const line of rl) {
  if (!line) continue;
  const c = JSON.parse(line);
  const value = readArena(new Uint8Array(Buffer.from(c.arena, 'base64')));
  const bytes = await render(value);
  const r = await timeIt(() => render(value), c.seconds);
  const w = await timeIt(async () => writeArena(value), Math.min(1, c.seconds));
  process.stdout.write(JSON.stringify({name: c.name, bytes, reps: r.reps, ns: r.ns,
    written_arena: Buffer.from(writeArena(value)).toString('base64'),
    write_arena_ns: w.ns / w.reps, rss_hwm: process.resourceUsage().maxRSS * 1024}) + '\n');
}
