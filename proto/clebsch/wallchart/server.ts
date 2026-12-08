// Chart of the Nuclides: live poster, nuclide pages and snapshots. See README.md.
//   bun server.ts                serve and snapshot on change
//   bun server.ts snap           one snapshot of every ink, then exit
//   bun server.ts export [DIR]   write a static copy of the site (default ./export)
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, renameSync, writeFileSync } from "node:fs";
import { dirname, join, resolve as abs } from "node:path";
import { INKS, type Ink } from "./cell";
import { HERE, inputsKey, nuclides, paperPath, plateIds } from "./data";
import { canvasPage, helpPage, nuclidePage, resolve } from "./pages";
import { chart } from "./poster";

const HOSTS = (process.env.HOST ?? "127.0.0.1").split(",").filter(Boolean);
const PORT = Number(process.env.PORT ?? 8793);
const SNAP_MINUTES = Number(process.env.SNAP_MINUTES ?? 3);
const SNAP_PLATES = (process.env.SNAP_PLATES ?? "semf,ws4").split(",").filter(Boolean);
const CHROMIUM = process.env.CHROMIUM ?? "/usr/bin/chromium";
const SNAPS = join(HERE, "snapshots");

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

interface Entry { time: string; ink: Choice; sha256: string; svg: string; png: string | null }
const INDEX = join(SNAPS, "index.json");
const readIndex = (): Entry[] => (existsSync(INDEX) ? JSON.parse(readFileSync(INDEX, "utf8")) : []);

function stamp(d = new Date()): string {
  const p = (v: number) => String(v).padStart(2, "0");
  return `${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}-${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}`;
}

/** The main edition is shot at natural size, the other inks at half size. */
async function screenshot(svgPath: string, pngPath: string, svg: string, scale: number): Promise<boolean> {
  const [, w, h] = svg.match(/width="(\d+)" height="(\d+)"/)!;
  const proc = Bun.spawn(["nice", "-n", "15", CHROMIUM, "--headless=new", "--disable-gpu", "--force-gpu-mem-available-mb=4096",
    "--hide-scrollbars", `--force-device-scale-factor=${scale}`, `--window-size=${w},${h}`, `--screenshot=${pngPath}`, `file://${svgPath}`],
    { stdout: "ignore", stderr: "ignore", timeout: 180_000 });
  return (await proc.exited) === 0 && existsSync(pngPath);
}

const seen = new Map<Choice, string>();
let snapping = false;
/** Write a snapshot for each ink whose SVG hash differs from its last one (all of them if force). */
async function snapshot(force = false): Promise<void> {
  if (snapping) return;
  snapping = true;
  try {
    mkdirSync(SNAPS, { recursive: true });
    for (const choice of snapChoices()) {
      try {
        const key = inputsKey(parseChoice(choice)[1]);
        if (!force && seen.get(choice) === key) continue;
        const { svg } = rendered(choice);
        const sha256 = createHash("sha256").update(svg).digest("hex");
        const last = readIndex().findLast((e) => e.ink === choice);
        if (!force && last?.sha256 === sha256 && last.png) { seen.set(choice, key); continue; }
        const base = `${stamp()}-${choice}`;
        const svgPath = join(SNAPS, `${base}.svg`), pngPath = join(SNAPS, `${base}.png`);
        writeFileSync(svgPath, svg);
        const ok = await screenshot(svgPath, pngPath, svg, choice === "colour" ? 1 : 0.5);
        const entry: Entry = { time: new Date().toISOString(), ink: choice, sha256, svg: `${base}.svg`, png: ok ? `${base}.png` : null };
        // Re-read: `bun run snap` may run beside the server.
        writeFileSync(INDEX + ".tmp", JSON.stringify([...readIndex(), entry], null, 1) + "\n");
        renameSync(INDEX + ".tmp", INDEX);
        seen.set(choice, key);
        console.log(`snapshot ${svgPath}${ok ? " + png" : " (png FAILED)"}`);
      } catch (e) {
        console.error(`snapshot ${choice}: ${e}`);
      }
    }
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
    if (path === "/" || path === "/index.html") return reply(req, canvasPage(allChoices()), "text/html");
    if (path === "/help.html") return reply(req, helpPage(), "text/html");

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

function exportSite(dir: string) {
  const put = (path: string, body: string) => {
    mkdirSync(dirname(join(dir, path)), { recursive: true });
    writeFileSync(join(dir, path), body);
  };
  const choices = snapChoices();
  put("index.html", canvasPage(choices));
  put("help.html", helpPage());
  for (const c of choices) put(`chart-${c}.svg`, rendered(c).svg);
  let papers = 0;
  for (const q of nuclides().list) {
    put(`nuclide/${q.id}/index.html`, nuclidePage(q));
    const p = paperPath(q);
    if (p) { put(`paper/${q.id}.txt`, readFileSync(p, "utf8")); papers++; }
  }
  console.log(`exported ${nuclides().list.length} nuclide pages, ${choices.length} charts, ${papers} papers to ${dir}`);
}

// ------------------------------------------------------------------ main

const command = process.argv[2];
if (command === "snap") await snapshot(true);
else if (command === "export") exportSite(abs(process.argv[3] ?? join(HERE, "export")));
else {
  for (const hostname of HOSTS) {
    const server = Bun.serve({ hostname, port: PORT, fetch: handle });
    console.log(`wallchart on http://${server.hostname}:${server.port}/`);
  }
  console.log(`snapshots every ${SNAP_MINUTES} min on change`);
  rendered("colour"); // warm the main edition before the first visitor
  await snapshot();
  setInterval(snapshot, SNAP_MINUTES * 60_000);
}
