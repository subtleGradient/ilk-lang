// Chart of the Nuclides: live poster, nuclide pages and snapshots. See README.md.
//   bun server.ts                serve and snapshot on change
//   bun server.ts snap           one snapshot set now (skips the debounce), then exit
//   bun server.ts export [DIR]   write a static copy of the site (default ./export)
import { createHash } from "node:crypto";
import { copyFileSync, existsSync, mkdirSync, readFileSync, renameSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join, resolve as abs } from "node:path";
import { INKS, type Ink } from "./cell";
import { HERE, drawn, inputsKey, nuclides, paperPath, plateIds } from "./data";
import { GLYPHS, glyphsStale, MANIFEST } from "./glyphs";
import { available, CLIENT, morphNucleus, morphPage } from "./morph";
import { canvasPage, helpPage, nuclidePage, resolve } from "./pages";
import { chart } from "./poster";
import { assemblies, assemblyId, assemblyPage, trefoilPage } from "./viewer3d";

const HOSTS = (process.env.HOST ?? "127.0.0.1").split(",").filter(Boolean);
const PORT = Number(process.env.PORT ?? 8793);
const SNAP_MINUTES = Number(process.env.SNAP_MINUTES ?? 3);
const SNAP_PLATES = (process.env.SNAP_PLATES ?? "semf,ws4").split(",").filter(Boolean);
const CHROMIUM = process.env.CHROMIUM ?? "/usr/bin/chromium";
const RENDER_GAP_MINUTES = Number(process.env.RENDER_GAP_MINUTES ?? 10);
const KEEP_SETS = Number(process.env.KEEP_SETS ?? 10);
const SNAPS = process.env.SNAP_DIR ?? join(HERE, "snapshots");
const GOLD_SLOT = join(HERE, "../../../tools/gold-slot");

/** "ba" or "residual-<plate>". */
type Choice = string;
function parseChoice(choice: Choice): [Ink, string] {
  const [ink, plate] = choice.startsWith("residual-") ? ["residual", choice.slice(9)] : [choice, ""];
  if (!INKS.includes(ink as Ink) || (ink === "residual" && !plateIds().includes(plate))) throw new RangeError(`unknown ink '${choice}'`);
  return [ink as Ink, plate];
}
const baseChoices = (): Choice[] => INKS.filter((i) => i !== "residual");
const allChoices = (): Choice[] => [...baseChoices(), ...plateIds().map((p) => `residual-${p}`)];
const snapChoices = (): Choice[] => [...baseChoices(), ...SNAP_PLATES.filter((p) => plateIds().includes(p)).map((p) => `residual-${p}`)];

const charts = new Map<string, { key: string; svg: string; gz: Uint8Array<ArrayBuffer> }>();
function rendered(choice: Choice) {
  const [ink, plate] = parseChoice(choice);
  const key = inputsKey(plate), hit = charts.get(choice);
  if (hit?.key === key) return hit;
  const svg = chart(ink, plate);
  const entry = { key, svg, gz: Bun.gzipSync(Buffer.from(svg), { level: 6 }) };
  charts.delete(choice);
  charts.set(choice, entry);
  while (charts.size > 10) charts.delete(charts.keys().next().value!); // a few MB each
  return entry;
}

// ------------------------------------------------------------------ snapshots

// A set is every ink, rendered together. `set` is its start time; entries written before sets had none.
interface Entry { set?: string; time: string; ink: Choice; sha256: string; svg: string; png: string | null }
const INDEX = join(SNAPS, "index.json");
const readIndex = (): Entry[] => (existsSync(INDEX) ? JSON.parse(readFileSync(INDEX, "utf8")) : []);
function writeIndex(entries: Entry[]) {
  writeFileSync(INDEX + ".tmp", JSON.stringify(entries, null, 1) + "\n");
  renameSync(INDEX + ".tmp", INDEX);
}
const setOf = (e: Entry) => e.set ?? e.svg.slice(0, 13);

function stamp(d = new Date()): string {
  const p = (v: number) => String(v).padStart(2, "0");
  return `${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}-${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}`;
}

/** Keep the last KEEP_SETS sets and the first set of each day. Only files the index names are ever removed. */
function prune() {
  const entries = readIndex();
  const sets = [...new Set(entries.map(setOf))].sort();
  const keep = new Set(sets.slice(-KEEP_SETS));
  const days = new Set<string>();
  for (const s of sets) if (!days.has(s.slice(0, 8))) { days.add(s.slice(0, 8)); keep.add(s); }
  const dropped = entries.filter((e) => !keep.has(setOf(e)));
  if (!dropped.length) return;
  for (const e of dropped) for (const file of [e.svg, e.png]) if (file) rmSync(join(SNAPS, file), { force: true });
  writeIndex(entries.filter((e) => keep.has(setOf(e))));
  console.log(`pruned ${new Set(dropped.map(setOf)).size} old snapshot set(s)`);
}

/** Runs inside gold-slot: PNGs for the SVGs of one set. The main edition is shot at natural size, the rest at half. */
async function renderSet(set: string) {
  for (const entry of readIndex().filter((e) => e.set === set)) {
    const svgPath = join(SNAPS, entry.svg), pngPath = svgPath.replace(/\.svg$/, ".png");
    const [, w, h] = readFileSync(svgPath, "utf8").match(/width="(\d+)" height="(\d+)"/)!;
    const proc = Bun.spawn([CHROMIUM, "--headless=new", "--disable-gpu", "--force-gpu-mem-available-mb=4096", "--hide-scrollbars",
      `--force-device-scale-factor=${entry.ink === "colour" ? 1 : 0.5}`, `--window-size=${w},${h}`, `--screenshot=${pngPath}`, `file://${svgPath}`],
      { stdout: "ignore", stderr: "ignore", timeout: 180_000 });
    const ok = (await proc.exited) === 0 && existsSync(pngPath);
    writeIndex(readIndex().map((e) => (e.svg === entry.svg ? { ...e, png: ok ? entry.svg.replace(/svg$/, "png") : null } : e)));
    console.log(`snapshot ${svgPath}${ok ? " + png" : " (png FAILED)"}`);
  }
}

const lastSetTime = () => Math.max(0, ...readIndex().map((e) => Date.parse(e.time)));
/** Capture the 3D glyphs anew (glyphs.ts, in gold's GPU slot). */
let lastCapture = 0;
async function captureGlyphs() {
  lastCapture = Date.now(); // a failing capture is retried no more often than sets are written
  const job = Bun.spawn([GOLD_SLOT, process.execPath, join(HERE, "glyphs.ts")],
    { cwd: HERE, env: { ...process.env, GOLD_SLOT_GPU: "1", GOLD_SLOT_ETA: "~1 min" }, stdout: "inherit", stderr: "inherit" });
  if ((await job.exited) !== 0) console.error("glyph capture failed; the poster keeps the pictures it has");
}
let checkedKey = "", snapping = false;
/** Write a new set if any ink has changed, at most one per RENDER_GAP_MINUTES (`force` skips both tests). */
async function snapshot(force = false): Promise<void> {
  if (snapping) return;
  snapping = true;
  try {
    mkdirSync(SNAPS, { recursive: true });
    // New pictures first, so the set shows them. They share the sets' debounce, except when there are none yet.
    if (glyphsStale() && (force || (!existsSync(MANIFEST) && !lastCapture) || Date.now() - Math.max(lastCapture, lastSetTime()) >= RENDER_GAP_MINUTES * 60_000)) await captureGlyphs();
    const choices = snapChoices();
    const key = choices.map((c) => `${c}=${inputsKey(parseChoice(c)[1])}`).join();
    if (!force && key === checkedKey) return;
    const svgs = choices.map((ink) => {
      const { svg } = rendered(ink);
      return { ink, svg, sha256: createHash("sha256").update(svg).digest("hex") };
    });
    const index = readIndex();
    const changed = svgs.some(({ ink, sha256 }) => {
      const last = index.findLast((e) => e.ink === ink);
      return !last?.png || last.sha256 !== sha256;
    });
    if (!force && !changed) { checkedKey = key; return; }
    if (!force && Date.now() - lastSetTime() < RENDER_GAP_MINUTES * 60_000) return; // a later tick takes it
    const set = stamp(), time = new Date().toISOString();
    const entries: Entry[] = svgs.map(({ ink, svg, sha256 }) => {
      writeFileSync(join(SNAPS, `${set}-${ink}.svg`), svg);
      return { set, time, ink, sha256, svg: `${set}-${ink}.svg`, png: null };
    });
    writeIndex([...readIndex(), ...entries]);
    // One slot, and so one desktop notice, for the whole set. It may wait here until gold has a free slot.
    const job = Bun.spawn([GOLD_SLOT, process.execPath, join(HERE, "server.ts"), "render", set],
      { cwd: HERE, env: { ...process.env, GOLD_SLOT_ETA: "~30 s" }, stdout: "inherit", stderr: "inherit" });
    const code = await job.exited;
    if (code !== 0) console.error(`snapshot set ${set}: gold-slot exited ${code}`);
    prune();
  } catch (e) {
    console.error(`snapshot: ${e}`);
  } finally {
    snapping = false;
  }
}

// ------------------------------------------------------------------ server

function reply(req: Request, body: string, type: string, gz?: Uint8Array<ArrayBuffer>): Response {
  const headers: Record<string, string> = { "content-type": `${type}; charset=utf-8`, "cache-control": "no-cache", vary: "accept-encoding" };
  const etag = `"${Bun.hash(body).toString(36)}"`;
  headers.etag = etag;
  if (req.headers.get("if-none-match") === etag) return new Response(null, { status: 304, headers });
  if (!/\bgzip\b/.test(req.headers.get("accept-encoding") ?? "")) return new Response(body, { headers });
  headers["content-encoding"] = "gzip";
  return new Response(gz ?? Bun.gzipSync(Buffer.from(body)), { headers });
}

const notFound = () => new Response("not found\n", { status: 404 });
const redirect = (to: string) => new Response(null, { status: 302, headers: { location: to } });

function handle(req: Request): Response {
  try {
    const url = new URL(req.url);
    const path = decodeURIComponent(url.pathname);
    const glyph = path.match(/^\/glyphs\/(nuc-\d+-\d+(?:-768)?\.webp)$/);
    if (glyph) {
      const file = join(GLYPHS, glyph[1]);
      return existsSync(file) ? new Response(readFileSync(file), { headers: { "content-type": "image/webp", "cache-control": "no-cache" } }) : notFound();
    }
    if (path === "/favicon.ico") return new Response(null, { status: 204 });
    if (path === "/" || path === "/index.html") return reply(req, canvasPage(allChoices()), "text/html");
    if (path === "/help.html") return reply(req, helpPage(), "text/html");
    if (path === "/3d.html" || path === "/3d") return reply(req, trefoilPage(), "text/html");
    if (path === "/3d/") return redirect("/3d");
    const asm = path.match(/^\/3d\/([A-Za-z0-9-]+)(\/(?:index\.html)?)?$/);
    if (asm) {
      const id = assemblyId(asm[1]);
      if (!id) return notFound();
      if (id !== asm[1] || !asm[2]) return redirect(`/3d/${id}/${url.search}`);
      return reply(req, assemblyPage(id), "text/html");
    }

    if (path === "/morph" || path === "/morph.html") return reply(req, morphPage(), "text/html");
    if (path === "/morph/") return redirect(`/morph${url.search}`); // the page's own links are relative to /
    if (path === "/morph.js") return reply(req, readFileSync(CLIENT, "utf8"), "text/javascript");
    const morph = path.match(/^\/morph\/data\/([A-Za-z0-9-]+)\.json$/);
    if (morph) {
      const body = morph[1] === "index" ? available() : morphNucleus(morph[1]);
      return body ? reply(req, JSON.stringify(body), "application/json") : notFound();
    }

    // the recorded tour (record.ts), if one has been made here
    if (path === "/morph-tour.mp4") {
      const video = Bun.file(join(SNAPS, "morph-tour.mp4"));
      return existsSync(join(SNAPS, "morph-tour.mp4")) ? new Response(video) : notFound();
    }

    const file = path.match(/^\/chart(?:-([A-Za-z0-9._-]+))?\.svg$/);
    if (file) {
      const ink = url.searchParams.get("ink") || "colour";
      const choice = file[1] ?? (ink === "residual" ? `residual-${url.searchParams.get("plate") || "semf"}` : ink);
      const entry = rendered(choice);
      return reply(req, entry.svg, "image/svg+xml", entry.gz);
    }

    const nuclide = path.match(/^\/nuclide\/([A-Za-z0-9-]+)(\/(?:index\.html)?)?$/);
    if (nuclide) {
      const q = resolve(nuclide[1]);
      if (!q) return notFound();
      // one canonical address, ending in a slash, so the relative links also work in the static export
      if (q.id !== nuclide[1] || !nuclide[2]) return redirect(`/nuclide/${q.id}/`);
      return reply(req, nuclidePage(q), "text/html");
    }

    const paper = path.match(/^\/paper\/(nuc-\d+-\d+)\.txt$/);
    if (paper) {
      const q = nuclides().byId.get(paper[1]), p = q && paperPath(q);
      return p ? reply(req, readFileSync(p, "utf8"), "text/plain") : notFound();
    }
    return notFound();
  } catch (e) {
    if (e instanceof RangeError) return new Response(`${e.message}\n`, { status: 400 });
    if (e instanceof URIError) return new Response("bad address\n", { status: 400 });
    console.error(e);
    return new Response("failed; see the server log\n", { status: 500 });
  }
}

// ------------------------------------------------------------------ static export

async function exportSite(dir: string) {
  if (glyphsStale()) await captureGlyphs();
  const put = (path: string, body: string) => {
    mkdirSync(dirname(join(dir, path)), { recursive: true });
    writeFileSync(join(dir, path), body);
  };
  const choices = snapChoices();
  put("index.html", canvasPage(choices));
  put("help.html", helpPage());
  put("3d.html", trefoilPage());
  for (const e of assemblies()?.nuclides ?? []) put(`3d/${e.id}/index.html`, assemblyPage(e.id));
  // the animation, with the paper's nuclei only (the zoo's would add a few hundred MB)
  put("morph.html", morphPage());
  put("morph.js", readFileSync(CLIENT, "utf8"));
  put("morph/data/index.json", JSON.stringify(available(true)));
  for (const [id] of available(true)) put(`morph/data/${id}.json`, JSON.stringify(morphNucleus(id)));
  for (const c of choices) put(`chart-${c}.svg`, rendered(c).svg);
  mkdirSync(join(dir, "glyphs"), { recursive: true });
  let glyphs = 0;
  for (const card of drawn().keys())
    for (const name of [`${card}.webp`, `${card}-768.webp`])
      if (existsSync(join(GLYPHS, name))) { copyFileSync(join(GLYPHS, name), join(dir, "glyphs", name)); glyphs++; }
  let papers = 0;
  for (const q of nuclides().list) {
    put(`nuclide/${q.id}/index.html`, nuclidePage(q));
    const p = paperPath(q);
    if (p) { put(`paper/${q.id}.txt`, readFileSync(p, "utf8")); papers++; }
  }
  console.log(`exported ${nuclides().list.length} nuclide pages, ${choices.length} charts, ${papers} papers, ${glyphs} glyph images to ${dir}`);
}

// ------------------------------------------------------------------ main

const command = process.argv[2];
if (command === "snap") await snapshot(true);
else if (command === "render") await renderSet(process.argv[3]); // used by snapshot(), under gold-slot
else if (command === "prune") prune();
else if (command === "export") await exportSite(abs(process.argv[3] ?? join(HERE, "export")));
else {
  for (const hostname of HOSTS) {
    const server = Bun.serve({ hostname, port: PORT, fetch: handle });
    console.log(`wallchart on http://${server.hostname}:${server.port}/`);
  }
  console.log(`checking every ${SNAP_MINUTES} min; at most one snapshot set per ${RENDER_GAP_MINUTES} min`);
  rendered("colour"); // warm the main edition before the first visitor
  await snapshot();
  setInterval(snapshot, SNAP_MINUTES * 60_000);
}
