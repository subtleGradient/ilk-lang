// The JS reader's evidence: read the sample stream over HTTP and match Python's decoded digests (sample/expect.json)
// bit for bit; follow a growing run with Range requests and a torn last line. Runs under Bun (serves the sample
// itself) or in a browser (test_js.html, with base = the page's sample/ URL).
//
//   bun proto/amtstream/test_js.mjs
import { listRuns, openRun, parseNpy, decodePart, halfToFloat, Run } from "./amtstream.js";

async function sha256(typed) {
  const d = await crypto.subtle.digest("SHA-256", typed.buffer.slice(typed.byteOffset, typed.byteOffset + typed.byteLength));
  return [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

export async function runAll(base, log = console.log) {
  const results = [];
  const ok = (name, cond, detail = "") => { results.push({ name, pass: !!cond, detail }); log(`${cond ? "PASS" : "FAIL"} ${name} ${detail}`); };
  const expect = await (await fetch(new URL("expect.json", base))).json();
  const { runs } = await listRuns(new URL("stream/", base).href);
  ok("listRuns", runs.length === 1 && runs[0].run === expect.run && runs[0].synthetic === true, runs.map((r) => r.run).join());
  const run = await openRun(new URL(`stream/${expect.run}/`, base).href, { verify: true });
  ok("records", run.records.length === expect.records, `${run.records.length}`);
  ok("synthetic flag", run.meta.synthetic === true && run.records.every((r) => r.synthetic === true));
  ok("end record", run.end?.data?.status === "ok");

  // every chunk, every encoding (f32, f16, q16, raw ints; plain and gzip): decoded bytes identical to Python's
  let n = 0, bad = [];
  for (const rec of run.records) {
    for (const part of Object.keys(rec.parts ?? {})) {
      const want = expect.parts[`${rec.seq}/${part}`];
      let { data } = await run.part(rec, part);
      if (data instanceof Float64Array && want.dtype === "<f4") data = Float32Array.from(data);
      const got = await sha256(data);
      if (got !== want.sha256 || data.length !== want.n) bad.push(`${rec.seq}/${part} ${rec.parts[part].enc}`);
      n++;
    }
  }
  ok("every chunk decodes bit-identical to Python (sha256 of decoded data, sha256 of stored file)", !bad.length && n === Object.keys(expect.parts).length, `${n} chunks ${bad.join(" ")}`);

  const sc = run.scalars();
  const same = (a, b) => a.length === b.length && [...a].every((x, i) => (b[i] === null ? Number.isNaN(x) : x === b[i]));
  ok("scalars (incl. NaN)", Object.keys(expect.scalars).every((k) => same(sc[k], expect.scalars[k])), Object.keys(sc).join(","));
  ok("time range", run.select({ kind: "field", name: "U", t0: 1, t1: 3 }).map((r) => r.step).join() === "5,10");

  const sl = await run.slice(run.select({ kind: "slice", name: "vort_z" })[1]);
  ok("slice", sl.data.length === 256 && sl.grid.shape.join() === "16,16" && sl.axis === "z", `${sl.shape}`);
  const pl = await run.polylines(run.select({ kind: "polylines" })[0]);
  ok("polylines", pl.lines.length === 1 && pl.lines[0].verts.length === 97 * 3 && pl.attrNames.join() === "curvature,vort_mag" && pl.lines[0].closed === true);
  const pa = await run.particles(run.select({ kind: "particles" })[2]);
  ok("particles", pa.ids.length === 64 && pa.pos.length === 192);
  const ev = run.events().map((e) => e.name).join();
  ok("events", ev === "start,reconnection,abort", ev);
  const U = await run.field(run.select({ kind: "field", name: "U" })[0]);
  ok("AMT tensor field", U.compShape.join() === "3,3" && U.data.length === 9 * 16 ** 3 && U.quant.mode === "q16");

  ok("halfToFloat", halfToFloat(Uint16Array.of(0x3c00, 0xc000, 0x7bff, 0x0001, 0x7c00)).join() === [1, -2, 65504, 2 ** -24, Infinity].join());

  // a run being written: Range refresh, torn last line held back, then completed
  const lines = [JSON.stringify({ seq: 0, kind: "scalars", name: "diag", t: 0, step: 0, values: { E: 1 }, parts: {} })];
  let body = lines[0] + "\n";
  let ranged = 0;
  const fake = async (url, init = {}) => {
    if (url.endsWith("run.json")) return new Response(JSON.stringify({ run: "live" }));
    const m = /bytes=(\d+)-/.exec(init.headers?.Range ?? "");
    const bytes = new TextEncoder().encode(body);
    if (m) { ranged++; return new Response(bytes.slice(+m[1]), { status: 206 }); }
    return new Response(bytes);
  };
  const live = await openRun("http://x/live/", { fetch: fake });
  const second = JSON.stringify({ seq: 1, kind: "scalars", name: "diag", t: 1, step: 1, values: { E: "nan" }, parts: {} });
  body += second.slice(0, 20);                         // torn
  const a = await live.refresh();
  body = body.slice(0, -20) + second + "\n";
  const b = await live.refresh();
  ok("live refresh (Range, torn line deferred)", live.records.length === 2 && a === 0 && b === 1 && ranged === 2 && Number.isNaN(live.scalars().E[1]), `${a},${b},${ranged}`);

  // a corrupted chunk is refused when verifying
  const corrupt = async (url, init) => {
    const r = await fetch(url, init);
    if (!url.endsWith(".npy") && !url.endsWith(".gz")) return r;
    const buf = new Uint8Array(await r.arrayBuffer()); buf[buf.length - 3] ^= 1;
    return new Response(buf);
  };
  const cr = await openRun(new URL(`stream/${expect.run}/`, base).href, { fetch: corrupt, verify: true });
  let refused = false;
  try { await cr.part(cr.select({ kind: "field" })[0]); } catch (e) { refused = /sha256/.test(e.message); }
  ok("verify refuses a corrupted chunk", refused);

  const fails = results.filter((r) => !r.pass).length;
  log(`${results.length - fails}/${results.length} passed`);
  return { results, fails };
}

if (typeof Bun !== "undefined" && import.meta.main) {
  const root = new URL("./sample/", import.meta.url).pathname;
  const server = Bun.serve({
    port: 0,
    async fetch(req) {
      const path = decodeURIComponent(new URL(req.url).pathname);
      const f = Bun.file(root + path.replace(/^\/+/, ""));
      if (path.includes("..") || !(await f.exists())) return new Response("no", { status: 404 });
      const m = /bytes=(\d+)-/.exec(req.headers.get("range") ?? "");
      if (m) return new Response(f.slice(+m[1]), { status: 206 });
      return new Response(f);
    },
  });
  const { fails } = await runAll(`http://localhost:${server.port}/`);
  server.stop(true);
  process.exit(fails ? 1 : 0);
}
