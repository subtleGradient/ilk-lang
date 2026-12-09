// The poster's 3D glyphs: each assembly's default (★) architecture, drawn by the /3d viewer in headless Chromium
// with a transparent background, from one camera. Writes glyphs/<card>.webp (256 px), glyphs/<card>-768.webp and
// glyphs/manifest.json. The images are never committed.
//   bun run glyphs        under tools/gold-slot (GPU), as the server runs it
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, mkdtempSync, readFileSync, renameSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { launch } from "./cdp";
import { ASSEMBLIES, assemblies, assemblyPage } from "./viewer3d";

export const GLYPHS = process.env.GLYPH_DIR ?? join(import.meta.dir, "glyphs");
export const MANIFEST = join(GLYPHS, "manifest.json");
// One camera for every nuclide; the light is the viewer's own (from the upper left, in front).
const CAMERA = { yaw: 0.5, pitch: -0.95, tube: 1.5 };
const SIZES = [256, 768];

/** Changes when the assemblies, the renderer or the capture settings do. */
export function glyphKey(): string {
  const h = createHash("sha256");
  for (const p of [ASSEMBLIES, join(import.meta.dir, "viewer3d.ts"), import.meta.path]) if (existsSync(p)) h.update(readFileSync(p));
  return h.digest("hex").slice(0, 16);
}
export function glyphsStale(): boolean {
  if (!assemblies()) return false;
  try { return JSON.parse(readFileSync(MANIFEST, "utf8")).key !== glyphKey(); } catch { return true; }
}

async function capture(camera: typeof CAMERA, out: string) {
  const all = assemblies();
  if (!all) throw new Error(`cannot read ${ASSEMBLIES}`);
  const key = glyphKey(), pages = mkdtempSync(join(tmpdir(), "wallchart-glyphs-"));
  mkdirSync(out, { recursive: true });
  let renderer = "";
  // the GPU first; SwiftShader if this machine gives headless Chromium no WebGL
  let browser = await launch(["--ignore-gpu-blocklist", "--enable-gpu"]);
  try {
    let tab = await browser.openTab();
    if (!await tab.js("!!document.createElement('canvas').getContext('webgl')")) {
      await browser.close();
      browser = await launch(["--use-angle=swiftshader", "--enable-unsafe-swiftshader"]);
      tab = await browser.openTab();
    }
    renderer = await tab.js("(() => { const g = document.createElement('canvas').getContext('webgl'), e = g.getExtension('WEBGL_debug_renderer_info'); return g.getParameter(e ? e.UNMASKED_RENDERER_WEBGL : g.RENDERER); })()");
    const cards: Record<string, string> = {};
    for (const nuc of all.nuclides) {
      const card = `nuc-${nuc.Z}-${nuc.N}`, page = join(pages, `${card}.html`);
      writeFileSync(page, assemblyPage(nuc.id));
      const v = (nuc.variants.find((x) => x.default) ?? nuc.variants[0]).key;
      await tab.send("Page.navigate", { url: `file://${page}?capture=1&v=${v}` });
      await tab.until(`document.title.startsWith(${JSON.stringify(nuc.id + " ")}) && typeof window.glyph === "function"`, `the ${nuc.id} viewer`);
      const urls: string[] = await tab.js(`window.glyph(${JSON.stringify({ ...camera, render: 1536, sizes: SIZES, quality: 0.86 })})`);
      if (!urls?.every((u) => u.startsWith("data:image/webp"))) throw new Error(`${nuc.id}: no WebP ${tab.errors.join(" | ")}`);
      urls.forEach((u, i) => {
        const file = join(out, `${card}${i ? `-${SIZES[i]}` : ""}.webp`);
        writeFileSync(file + ".tmp", Buffer.from(u.slice(u.indexOf(",") + 1), "base64"));
        renameSync(file + ".tmp", file);
      });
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

if (import.meta.main) await capture({ ...CAMERA, ...JSON.parse(process.env.GLYPH_CAMERA ?? "{}") }, GLYPHS);
