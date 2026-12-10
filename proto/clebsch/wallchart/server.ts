// Chart of the Nuclides: live poster, nuclide pages and snapshots. See README.md.
//   bun server.ts                serve and snapshot on change
//   bun server.ts snap           one snapshot set now (skips the debounce), then exit
//   bun server.ts export [DIR]   write a static copy of the site (default ./export)
//   bun server.ts serve          serve only: no snapshots, no zoo pictures (for tests on a spare port)
//   bun server.ts zoo            picture the zoo now and archive its round, then exit
import { createHash } from "node:crypto";
import { copyFileSync, cpSync, existsSync, mkdirSync, readdirSync, readFileSync, renameSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join, resolve as abs } from "node:path";
import { INKS, type Ink } from "./cell";
import { HERE, drawn, inputsKey, nuclides, paperPath, plateIds } from "./data";
import { GLYPHS, glyphsStale, MANIFEST, zooStale } from "./glyphs";
import { ZOO_GLYPHS, zooIndex, zooManifest, zooShapeText } from "./zooData";
import { available, CLIENT, morphNucleus, morphPage } from "./morph";
import { ansatzText, LIVE_CLIENT, LIVE_SIM, LIVE_WORKER, livePage, relaxedText } from "./live";
import { canvasPage, helpPage, nuclidePage, resolve } from "./pages";
import { chart } from "./poster";
import { assemblies, assemblyId, assemblyPage, TREFOILGL, trefoilPage, zooPage } from "./viewer3d";

const HOSTS = (process.env.HOST ?? "127.0.0.1").split(",").filter(Boolean);
const PORT = Number(process.env.PORT ?? 8793);
const SNAP_MINUTES = Number(process.env.SNAP_MINUTES ?? 3);
const SNAP_PLATES = (process.env.SNAP_PLATES ?? "semf,ws4").split(",").filter(Boolean);
const CHROMIUM = process.env.CHROMIUM ?? "/usr/bin/chromium";
const RENDER_GAP_MINUTES = Number(process.env.RENDER_GAP_MINUTES ?? 10);
const KEEP_SETS = Number(process.env.KEEP_SETS ?? 10);
const SNAPS = process.env.SNAP_DIR ?? join(HERE, "snapshots");
const ZOO_GAP_MINUTES = Number(process.env.ZOO_GAP_MINUTES ?? 15);
const ZOO_SNAPS = join(SNAPS, "zoo"); // one colour poster per pictured zoo round; never pruned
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
const CHARTS_KEPT = 3; // about 15 MB each with the zoo\'s pictures: gold is short of memory
function rendered(choice: Choice) {
  const [ink, plate] = parseChoice(choice);
  const key = inputsKey(plate), hit = charts.get(choice);
  if (hit?.key === key) return hit;
  const svg = chart(ink, plate);
  const entry = { key, svg, gz: Bun.gzipSync(Buffer.from(svg), { level: 6 }) };
  charts.delete(choice);
  charts.set(choice, entry);
  while (charts.size > CHARTS_KEPT) charts.delete(charts.keys().next().value!);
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

/** Headless Chromium picture of an SVG file. */
async function shoot(svgPath: string, pngPath: string, scale: number): Promise<boolean> {
  const head = readFileSync(svgPath).subarray(0, 400).toString();
  const [, w, h] = head.match(/width="(\d+)" height="(\d+)"/)!;
  const proc = Bun.spawn([CHROMIUM, "--headless=new", "--disable-gpu", "--force-gpu-mem-available-mb=4096", "--hide-scrollbars",
    `--force-device-scale-factor=${scale}`, `--window-size=${w},${h}`, `--screenshot=${pngPath}`, `file://${svgPath}`],
    { stdout: "ignore", stderr: "ignore", timeout: 300_000 });
  return (await proc.exited) === 0 && existsSync(pngPath);
}

/** Runs inside gold-slot: PNGs for the SVGs of one set. The main edition is shot at natural size, the rest at half. */
async function renderSet(set: string) {
  for (const entry of readIndex().filter((e) => e.set === set)) {
    const svgPath = join(SNAPS, entry.svg), pngPath = svgPath.replace(/\.svg$/, ".png");
    const ok = await shoot(svgPath, pngPath, entry.ink === "colour" ? 1 : 0.5);
    writeIndex(readIndex().map((e) => (e.svg === entry.svg ? { ...e, png: ok ? entry.svg.replace(/svg$/, "png") : null } : e)));
    console.log(`snapshot ${svgPath}${ok ? " + png" : " (png FAILED)"}`);
  }
}

const roundName = (round: number) => `round-${String(round).padStart(3, "0")}-colour`;
/** Runs inside gold-slot: the PNG of an archived zoo round. */
async function renderZoo(name: string) {
  const svg = join(ZOO_SNAPS, `${name}.svg`);
  const ok = await shoot(svg, join(ZOO_SNAPS, `${name}.png`), 1);
  writeFileSync(svg + ".gz", Bun.gzipSync(readFileSync(svg)));
  rmSync(svg);
  console.log(`zoo snapshot ${name}${ok ? "" : " (png FAILED)"}`);
}
/** Keep the colour poster as it stands for the pictured round, to compare rounds. */
async function archiveZoo() {
  const m = zooManifest();
  if (!m) return;
  mkdirSync(ZOO_SNAPS, { recursive: true });
  const name = roundName(m.banner.round);
  writeFileSync(join(ZOO_SNAPS, `${name}.svg`), rendered("colour").svg);
  const job = Bun.spawn([GOLD_SLOT, process.execPath, join(HERE, "server.ts"), "zoorender", name],
    { cwd: HERE, env: { ...process.env, GOLD_SLOT_ETA: "~1 min" }, stdout: "inherit", stderr: "inherit" });
  if ((await job.exited) !== 0) console.error(`zoo snapshot ${name} failed`);
}
let lastZoo = 0, picturing = false;
/** Picture changed zoo shapes, at most once per ZOO_GAP_MINUTES, then archive the poster for that round. */
async function zooTick(force = false): Promise<void> {
  const since = Date.now() - Math.max(lastZoo, Date.parse(zooManifest()?.time ?? "") || 0);
  if (picturing || !zooStale() || (!force && since < ZOO_GAP_MINUTES * 60_000)) return;
  picturing = true;
  lastZoo = Date.now();
  try {
    // its own memory-capped scope: gold has been run out of memory before
    const job = Bun.spawn([GOLD_SLOT, "systemd-run", "--user", "--scope", "-q", `--unit=wallchart-zoo-${Date.now()}`,
      "-p", "MemoryMax=3G", "-p", "MemorySwapMax=512M", process.execPath, join(HERE, "glyphs.ts"), "zoo"],
      { cwd: HERE, env: { ...process.env, GOLD_SLOT_GPU: "1", GOLD_SLOT_ETA: "~3 min" }, stdout: "inherit", stderr: "inherit" });
    if ((await job.exited) !== 0) console.error("zoo capture failed; the poster keeps the pictures it has");
    else await archiveZoo();
  } catch (e) {
    console.error(`zoo: ${e}`);
  } finally {
    picturing = false;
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
    // zoo-only changes are archived by zooTick, not as full sets
    const key = choices.map((c) => `${c}=${inputsKey(parseChoice(c)[1], false)}`).join();
    if (!force && key === checkedKey) return;
    // draw one at a time into temporary files: all of them at once is a lot of memory
    const svgs = choices.map((ink) => {
      const { svg } = rendered(ink);
      writeFileSync(join(SNAPS, `.next-${ink}.svg`), svg);
      return { ink, sha256: createHash("sha256").update(svg).digest("hex") };
    });
    const index = readIndex();
    const changed = svgs.some(({ ink, sha256 }) => {
      const last = index.findLast((e) => e.ink === ink);
      return !last?.png || last.sha256 !== sha256;
    });
    if (!force && !changed) { checkedKey = key; return; }
    if (!force && Date.now() - lastSetTime() < RENDER_GAP_MINUTES * 60_000) return; // a later tick takes it
    const set = stamp(), time = new Date().toISOString();
    const entries: Entry[] = svgs.map(({ ink, sha256 }) => {
      renameSync(join(SNAPS, `.next-${ink}.svg`), join(SNAPS, `${set}-${ink}.svg`));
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
    for (const c of snapChoices()) rmSync(join(SNAPS, `.next-${c}.svg`), { force: true });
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

/** The "simulate" link of the 3D pages, added here so that viewer3d.ts stays untouched (another worker owns it). */
const withSimulate = (html: string, id: string) =>
  html.replace("</style></head>", ".zoo header>#live{display:inline}</style></head>").replace("</header>", ` <a id="live" href="/live/${id}">▶ simulate</a></header>`);
const notFound = () => new Response("not found\n", { status: 404 });
const redirect = (to: string) => new Response(null, { status: 302, headers: { location: to } });

function handle(req: Request): Response {
  try {
    const url = new URL(req.url);
    const path = decodeURIComponent(url.pathname);
    const glyph = path.match(/^\/glyphs\/((?:nuc-\d+-\d+(?:-768)?|zoo\/nuc-\d+-\d+(?:-thumb)?|zoo\/history\/nuc-\d+-\d+-r\d+)\.webp)$/);
    if (glyph) {
      const file = join(GLYPHS, glyph[1]);
      return existsSync(file) ? new Response(readFileSync(file), { headers: { "content-type": "image/webp", "cache-control": "no-cache" } }) : notFound();
    }
    const zooView = path.match(/^\/3d\/zoo\/(nuc-\d+-\d+)(\/(?:index\.html)?)?$/);
    if (zooView) {
      if (!zooView[2]) return redirect(`/3d/zoo/${zooView[1]}/${url.search}`);
      const text = zooShapeText(zooView[1]), index = zooIndex();
      return text && index ? reply(req, withSimulate(zooPage(zooView[1], JSON.parse(text), index.curve), zooView[1]), "text/html") : notFound();
    }
    if (path === "/zoo" || path === "/zoo/") return reply(req, zooRounds(), "text/html");
    const zooShot = path.match(/^\/zoo\/(round-\d+-colour\.(?:png|svg\.gz))$/);
    if (zooShot) {
      const file = join(ZOO_SNAPS, zooShot[1]);
      return existsSync(file) ? new Response(Bun.file(file)) : notFound();
    }
    if (path === "/favicon.ico") return new Response(null, { status: 204 });
    if (path === "/" || path === "/index.html") return reply(req, canvasPage(allChoices()), "text/html");
    if (path === "/help.html") return reply(req, helpPage(), "text/html");
    if (path === "/3d.html" || path === "/3d") return reply(req, trefoilPage().replace("</header>", ` <a href="/live/4He">▶ simulate a nucleus</a></header>`), "text/html");
    if (path === "/3d/") return redirect("/3d");
    const asm = path.match(/^\/3d\/([A-Za-z0-9-]+)(\/(?:index\.html)?)?$/);
    if (asm) {
      const id = assemblyId(asm[1]);
      if (!id) return notFound();
      if (id !== asm[1] || !asm[2]) return redirect(`/3d/${id}/${url.search}`);
      return reply(req, withSimulate(assemblyPage(id), id), "text/html");
    }

    if (path === "/morph" || path === "/morph.html") return reply(req, morphPage(), "text/html");
    if (path === "/morph/") return redirect(`/morph${url.search}`); // the page's own links are relative to /
    if (path === "/morph.js") return reply(req, readFileSync(CLIENT, "utf8"), "text/javascript");
    if (path === "/trefoilgl.js") return reply(req, readFileSync(TREFOILGL, "utf8"), "text/javascript"); // the shared renderer (/3d, /morph, /live)
    const morph = path.match(/^\/morph\/data\/([A-Za-z0-9-]+)\.json$/);
    if (morph) {
      const body = morph[1] === "index" ? available() : morphNucleus(morph[1]);
      return body ? reply(req, JSON.stringify(body), "application/json") : notFound();
    }

    // /live: the real-time simulation (live.ts, live.client.js)
    if (path === "/live" || path === "/live/") return redirect(`/live/4He${url.search}`);
    if (path === "/live.js") return reply(req, readFileSync(LIVE_CLIENT, "utf8"), "text/javascript");
    if (path === "/live.sim.js") return reply(req, readFileSync(LIVE_SIM, "utf8"), "text/javascript");
    if (path === "/live.worker.js") return reply(req, readFileSync(LIVE_WORKER, "utf8"), "text/javascript");
    const ansatz = path.match(/^\/live\/ansatz\/(nuc-\d+-\d+)\.json$/);
    if (ansatz) { const text = ansatzText(ansatz[1]); return text ? reply(req, text, "application/json") : notFound(); }
    const relaxed = path.match(/^\/live\/relaxed\/(nuc-\d+-\d+)\.json$/);
    if (relaxed) { const text = relaxedText(relaxed[1]); return text ? reply(req, text, "application/json") : notFound(); }
    const live = path.match(/^\/live\/([A-Za-z0-9-]+)\/?$/);
    if (live) {
      const nuc = morphNucleus(live[1]);
      return nuc ? reply(req, livePage(nuc), "text/html") : notFound();
    }
    if (path === "/live-tour.mp4") {
      const video = Bun.file(join(SNAPS, "live-tour.mp4"));
      return existsSync(join(SNAPS, "live-tour.mp4")) ? new Response(video) : notFound();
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

/** The archived posters, one per pictured zoo round. */
function zooRounds(): string {
  const files = existsSync(ZOO_SNAPS) ? readdirSync(ZOO_SNAPS).filter((f) => /^round-\d+-colour\.png$/.test(f)).sort() : [];
  return `<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Zoo search rounds</title>
<style>body{font:15px/1.5 system-ui;margin:20px}img{width:min(100%,900px);border:1px solid #999;display:block}</style>
<h1>The poster, round by round (OURS zoo search)</h1><p>Open two in separate tabs and flip between them. Each PNG is the whole poster at natural size. <a href="/">live poster</a></p>
${files.reverse().map((f) => `<h2>${f.slice(0, 9).replace("-", " ")}</h2><p><a href="/zoo/${f}">PNG</a> · <a href="/zoo/${f.replace("png", "svg.gz")}">SVG (gzipped)</a></p>`).join("") || "<p>None yet.</p>"}`;
}

// ------------------------------------------------------------------ static export

async function exportSite(dir: string) {
  if (glyphsStale()) await captureGlyphs();
  if (!zooManifest()) await zooTick(true);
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
  put("trefoilgl.js", readFileSync(TREFOILGL, "utf8"));
  put("morph/data/index.json", JSON.stringify(available(true)));
  for (const [id] of available(true)) put(`morph/data/${id}.json`, JSON.stringify(morphNucleus(id)));
  for (const c of choices) put(`chart-${c}.svg`, rendered(c).svg);
  mkdirSync(join(dir, "glyphs"), { recursive: true });
  let glyphs = 0;
  for (const card of drawn().keys())
    for (const name of [`${card}.webp`, `${card}-768.webp`])
      if (existsSync(join(GLYPHS, name))) { copyFileSync(join(GLYPHS, name), join(dir, "glyphs", name)); glyphs++; }
  if (zooManifest()) { cpSync(ZOO_GLYPHS, join(dir, "glyphs", "zoo"), { recursive: true }); }
  let papers = 0;
  for (const q of nuclides().list) {
    put(`nuclide/${q.id}/index.html`, nuclidePage(q, false));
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
else if (command === "zoo") await zooTick(true);
else if (command === "zooarchive") await archiveZoo();
else if (command === "zoorender") await renderZoo(process.argv[3]); // used by archiveZoo(), under gold-slot
else if (command === "export") await exportSite(abs(process.argv[3] ?? join(HERE, "export")));
else {
  for (const hostname of HOSTS) {
    const server = Bun.serve({ hostname, port: PORT, fetch: handle });
    console.log(`wallchart on http://${server.hostname}:${server.port}/`);
  }
  if (command !== "serve") {
    console.log(`checking every ${SNAP_MINUTES} min; at most one snapshot set per ${RENDER_GAP_MINUTES} min`);
    rendered("colour"); // warm the main edition before the first visitor
    const tick = async () => { await zooTick(); await snapshot(); };
    await tick();
    setInterval(tick, SNAP_MINUTES * 60_000);
  }
}
