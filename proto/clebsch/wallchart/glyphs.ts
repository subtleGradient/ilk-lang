// The poster's 3D glyphs: each assembly's default (★) architecture, drawn by the /3d viewer in headless Chromium
// with a transparent background, from one camera. Writes glyphs/<card>.webp (256 px), glyphs/<card>-768.webp and
// glyphs/manifest.json. The images are never committed.
//   bun run glyphs        under tools/gold-slot (GPU), as the server runs it
import { createHash } from "node:crypto";
import { copyFileSync, existsSync, mkdirSync, mkdtempSync, readFileSync, renameSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { launch } from "./cdp";
import { FIELD, HEAVY_A, fieldScale, shapeOf } from "./shape";
import { ASSEMBLIES, assemblies, assemblyPage, batchPage } from "./viewer3d";
import { GLYPHS, ZOO_GLYPHS, ZOO_INDEX, ZOO_MANIFEST, historyName, roundEnergies, zooIndex, zooManifest, zooShapeText, type ZooManifest } from "./zooData";

export { GLYPHS };
export const MANIFEST = join(GLYPHS, "manifest.json");
// One camera for every nuclide; the light is the viewer's own (from the upper left, in front).
const CAMERA = { yaw: 0.5, pitch: -0.95, tube: 1.5 };
const SIZES = [256, 768];

/** Changes when the assemblies, the renderer or the capture settings do. */
export function glyphKey(): string {
  const h = createHash("sha256");
  for (const p of [ASSEMBLIES, join(import.meta.dir, "viewer3d.ts"), join(import.meta.dir, "shape.ts"), import.meta.path]) if (existsSync(p)) h.update(readFileSync(p));
  return h.digest("hex").slice(0, 16);
}
export function glyphsStale(): boolean {
  if (!assemblies()) return false;
  try { return JSON.parse(readFileSync(MANIFEST, "utf8")).key !== glyphKey(); } catch { return true; }
}

// the GPU first; SwiftShader if this machine gives headless Chromium no WebGL
async function webgl() {
  let browser = await launch(["--ignore-gpu-blocklist", "--enable-gpu"]);
  let tab = await browser.openTab();
  if (!await tab.js("!!document.createElement('canvas').getContext('webgl')")) {
    await browser.close();
    browser = await launch(["--use-angle=swiftshader", "--enable-unsafe-swiftshader"]);
    tab = await browser.openTab();
  }
  return { browser, tab };
}
const save = (file: string, url: string) => {
  writeFileSync(file + ".tmp", Buffer.from(url.slice(url.indexOf(",") + 1), "base64"));
  renameSync(file + ".tmp", file);
};

async function capture(camera: typeof CAMERA, out: string) {
  const all = assemblies();
  if (!all) throw new Error(`cannot read ${ASSEMBLIES}`);
  const key = glyphKey(), pages = mkdtempSync(join(tmpdir(), "wallchart-glyphs-"));
  mkdirSync(out, { recursive: true });
  let renderer = "";
  const { browser, tab } = await webgl();
  try {
    renderer = await tab.js("(() => { const g = document.createElement('canvas').getContext('webgl'), e = g.getExtension('WEBGL_debug_renderer_info'); return g.getParameter(e ? e.UNMASKED_RENDERER_WEBGL : g.RENDERER); })()");
    const cards: Record<string, string> = {};
    for (const nuc of all.nuclides) {
      const card = `nuc-${nuc.Z}-${nuc.N}`, page = join(pages, `${card}.html`);
      writeFileSync(page, assemblyPage(nuc.id, true)); // the page is read from disk: the renderer is inlined
      const v = (nuc.variants.find((x) => x.default) ?? nuc.variants[0]).key;
      await tab.send("Page.navigate", { url: `file://${page}?capture=1&v=${v}` });
      await tab.until(`document.title.startsWith(${JSON.stringify(nuc.id + " ")}) && typeof window.glyph === "function"`, `the ${nuc.id} viewer`);
      const urls: string[] = await tab.js(`window.glyph(${JSON.stringify({ ...camera, render: 1536, sizes: SIZES, quality: 0.86 })})`);
      if (!urls?.every((u) => u.startsWith("data:image/webp"))) throw new Error(`${nuc.id}: no WebP ${tab.errors.join(" | ")}`);
      urls.forEach((u, i) => save(join(out, `${card}${i ? `-${SIZES[i]}` : ""}.webp`), u));
      cards[card] = v;
    }
    if (tab.errors.length) throw new Error(tab.errors.join(" | "));
    writeFileSync(join(out, "manifest.json"), JSON.stringify({ key, camera, renderer, cards }, null, 1) + "\n");
    console.log(`${Object.keys(cards).length} glyphs in ${out} (${renderer})`);
  } finally {
    await browser.close();
    rmSync(pages, { recursive: true, force: true });
  }
}

// ------------------------------------------------------------------ the zoo

// 256 px sharp for detail views; 64 px with the blur baked in for the poster, which inlines all 3,340 of them.
const ZOO_SHOT = { ...CAMERA, render: 384, sizes: [256, 64], quality: 0.8, softQuality: 0.92, blur: { 64: 0.5 } };
const RECYCLE = 500; // a fresh browser every so often keeps its memory flat

/** True when the zoo has shapes (or the renderer changes) that the pictures do not show. */
export function zooStale(): boolean {
  const index = zooIndex(), have = zooManifest();
  if (!index) return false;
  return !have || have.key !== glyphKey() || index.nuclides.some((e) => have.cards[e.card_id]?.hash !== e.sha256_16);
}

/** Picture every zoo shape whose content hash changed, one file at a time. */
async function captureZoo() {
  const index = zooIndex();
  if (!index) return console.log(`no ${ZOO_INDEX}`);
  const key = glyphKey(), old = zooManifest(), t0 = Date.now();
  const history = join(ZOO_GLYPHS, "history");
  mkdirSync(history, { recursive: true });
  const cards: ZooManifest["cards"] = { ...old?.cards };
  const todo = index.nuclides.filter((e) => old?.key !== key || cards[e.card_id]?.hash !== e.sha256_16 || !existsSync(join(ZOO_GLYPHS, `${e.card_id}-thumb.webp`)));
  const pages = mkdtempSync(join(tmpdir(), "wallchart-zoo-")), page = join(pages, "batch.html");
  writeFileSync(page, batchPage(index.curve));
  let session: Awaited<ReturnType<typeof webgl>> | undefined, done = 0, failed = 0;
  const drew: [string, number][] = [];
  try {
    for (const e of todo) {
      if (done % RECYCLE === 0) {
        await session?.browser.close();
        session = await webgl();
        await session.tab.send("Page.navigate", { url: `file://${page}?capture=1` });
        await session.tab.until(`typeof window.glyphOf === "function"`, "the batch page");
      }
      done++;
      const text = zooShapeText(e.card_id);
      if (!text) { failed++; continue; }
      // the search may have rewritten the file since the index was read: record what was drawn
      const hash = createHash("sha256").update(text).digest("hex").slice(0, 16), shape = JSON.parse(text);
      const urls: string[] | undefined = await session!.tab.js(`window.glyphOf(${JSON.stringify(shape.trefoils)}, ${JSON.stringify(ZOO_SHOT)})`);
      if (!urls?.every((u) => u.startsWith("data:image/webp"))) throw new Error(`${e.card_id}: no WebP ${session!.tab.errors.join(" | ")}`);
      save(join(ZOO_GLYPHS, `${e.card_id}.webp`), urls[0]);
      // heavy nuclei read as identical balls from outside: slice them, on a common scale
      const o = shapeOf(shape.trefoils), A = shape.trefoils.length;
      let thumb = urls[1];
      if (A >= HEAVY_A) {
        const radius = Math.sqrt((5 / 3) * o.rms ** 2);
        thumb = await session!.tab.js(`window.sliceOf(${JSON.stringify(shape.trefoils)}, ${JSON.stringify({ view: o.view, mean: o.mean, radius, field: FIELD,
          k: fieldScale(o.axes), px: 384, out: 96, blur: 0.35, quality: 0.92 })})`);
        if (!thumb?.startsWith("data:image/webp")) throw new Error(`${e.card_id}: no slice ${session!.tab.errors.join(" | ")}`);
      }
      save(join(ZOO_GLYPHS, `${e.card_id}-thumb.webp`), thumb);
      const overall = { axes: o.axes, beta: o.beta, gamma: o.gamma, rms: o.rms };
      const past = (cards[e.card_id]?.history ?? []).filter(([r, , s]) => r < shape.round && s);
      cards[e.card_id] = { hash, round: shape.round, energy: shape.energy, A, shape: overall, e0: null, d1: null,
        history: [...past, [shape.round, shape.energy, overall]] };
      drew.push([e.card_id, shape.round]);
      if (done % 500 === 0) console.log(`zoo glyphs: ${done} of ${todo.length}`);
    }
    if (session?.tab.errors.length) throw new Error(session.tab.errors.slice(0, 5).join(" | "));
    // A canvas keeps WebP alpha lossless, which doubles the poster. ImageMagick, one image at a time, does not.
    for (let i = 0; i < drew.length; i += 400) {
      const files = drew.slice(i, i + 400).map(([card]) => join(ZOO_GLYPHS, `${card}-thumb.webp`));
      const p = Bun.spawnSync(["magick", "mogrify", "-quality", "55", "-define", "webp:alpha-quality=50", "-define", "webp:method=4", ...files]);
      if (!p.success) console.error(`magick: thumbnails left large: ${p.stderr.toString().slice(0, 300)}`);
    }
    for (const [card, round] of drew) copyFileSync(join(ZOO_GLYPHS, `${card}-thumb.webp`), join(history, historyName(card, round)));
    const ec = index.energy_change;
    // progress, for every nuclide, whether or not its picture changed
    const start = roundEnergies(0), before = roundEnergies(index.round - 1);
    for (const e of index.nuclides) {
      const c = cards[e.card_id];
      if (!c) continue;
      const was = before.get(e.card_id);
      c.e0 = start.get(e.card_id) ?? null;
      c.d1 = was ? (100 * (was - e.energy)) / Math.abs(was) : null;
    }
    const manifest: ZooManifest = { key, time: new Date().toISOString(), cards, banner: { round: index.round, improved: index.improved_this_round,
      pct_vs_prev: ec.pct_vs_prev, pct_vs_round0: ec.pct_vs_round0, n_nuclides: index.n_nuclides } };
    writeFileSync(ZOO_MANIFEST + ".tmp", JSON.stringify(manifest));
    renameSync(ZOO_MANIFEST + ".tmp", ZOO_MANIFEST);
    console.log(`zoo round ${index.round}: ${done - failed} of ${index.n_nuclides} pictured anew in ${((Date.now() - t0) / 1000).toFixed(0)} s${failed ? `, ${failed} files missing` : ""}`);
  } finally {
    await session?.browser.close();
    rmSync(pages, { recursive: true, force: true });
  }
}

if (import.meta.main) {
  if (process.argv[2] === "zoo") await captureZoo();
  else await capture({ ...CAMERA, ...JSON.parse(process.env.GLYPH_CAMERA ?? "{}") }, GLYPHS);
}
