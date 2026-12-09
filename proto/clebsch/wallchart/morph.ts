// /morph: an animation between two nuclei, or along a chain of them. OURS: artistic and approximate, not a
// simulation of anything nuclear. Only the two end states are data; every in-between is drawn by morph.client.js.
//   /morph?from=4He&to=6Li     one transition
//   /morph?tour=light          a chain (light | stable | iso-<Z> | a comma list such as 1H,4He,12C)
// A nucleus comes from the paper's placement (data/assemblies.json, default architecture) where there is one,
// else from the zoo search (data/zoo/best.json, if that file exists).
import { readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { assemblies } from "./viewer3d";

export const CLIENT = join(import.meta.dir, "morph.client.js");
const ZOO = process.env.ZOO_BEST ?? join(import.meta.dir, "data", "zoo", "best.json");

interface Trefoil { kind: "p" | "n"; centre: number[]; frame: number[][]; b_u: number; scale_fm: number; r_t_fm: number }
export interface Nucleus { id: string; Z: number; N: number; source: "paper" | "zoo"; note: string; trefoils: Trefoil[] }

const slim = (t: Trefoil): Trefoil => ({ kind: t.kind, centre: t.centre, frame: t.frame, b_u: t.b_u, scale_fm: t.scale_fm, r_t_fm: t.r_t_fm });
const ELEMENTS = "n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og".split(" ");

// The zoo file is large and rewritten once a round, so it is parsed only when its mtime changes, and kept as one
// string per nuclide.
let zoo: { mtime: number; round: number; map: Map<string, string> } | undefined;
function zooMap() {
  try {
    const mtime = statSync(ZOO).mtimeMs;
    if (zoo?.mtime !== mtime) {
      const doc = JSON.parse(readFileSync(ZOO, "utf8"));
      zoo = { mtime, round: doc.round, map: new Map(doc.nuclides.map((e: any) => [`${e.Z}-${e.N}`, JSON.stringify(e.trefoils.map(slim))])) };
    }
  } catch (e: any) {
    if (e?.code !== "ENOENT") console.error(`zoo best.json unreadable: ${e}`);
  }
  return zoo;
}

const idOf = (z: number, n: number) => `${z + n}${ELEMENTS[z] ?? "X"}`;

export function nucleus(z: number, n: number): Nucleus | undefined {
  const paper = assemblies()?.nuclides.find((e) => e.Z === z && e.N === n);
  if (paper) {
    const v = paper.variants.find((x) => x.default) ?? paper.variants[0];
    return { id: paper.id, Z: z, N: n, source: "paper", note: v.label, trefoils: (v.trefoils as Trefoil[]).map(slim) };
  }
  const hit = zooMap()?.map.get(`${z}-${n}`);
  return hit ? { id: idOf(z, n), Z: z, N: n, source: "zoo", note: `zoo search, round ${zoo!.round} (ours, rough)`, trefoils: JSON.parse(hit) } : undefined;
}

/** Every nuclide that can be drawn, as [id, Z, N, from the paper], by A then Z. */
export function available(paperOnly = false): [string, number, number, number][] {
  const all = new Map<string, [string, number, number, number]>();
  if (!paperOnly) for (const key of zooMap()?.map.keys() ?? []) {
    const [z, n] = key.split("-").map(Number);
    all.set(key, [idOf(z, n), z, n, 0]);
  }
  for (const e of assemblies()?.nuclides ?? []) all.set(`${e.Z}-${e.N}`, [e.id, e.Z, e.N, 1]);
  return [...all.values()].sort((a, b) => a[1] + a[2] - b[1] - b[2] || a[1] - b[1]);
}

/** "4He", "He4", "he-4" or "nuc-2-2" */
export function morphNucleus(alias: string): Nucleus | undefined {
  const card = alias.match(/^nuc-(\d+)-(\d+)$/);
  if (card) return nucleus(+card[1], +card[2]);
  const m = alias.match(/^(\d+)-?([A-Za-z]+)$/) ?? alias.match(/^([A-Za-z]+)-?(\d+)$/);
  if (!m) return undefined;
  const [a, sym] = /\d/.test(m[1]) ? [+m[1], m[2]] : [+m[2], m[1]];
  const z = ELEMENTS.findIndex((s) => s.toLowerCase() === sym.toLowerCase() && s !== "n");
  return z < 0 || a < z ? undefined : nucleus(z, a - z);
}

export const morphPage = () => `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Morphing nuclei · Chart of the Nuclides</title>
<style>
html,body{margin:0;height:100%;background:#07090f;color:#e8e8ea;font:14px/1.4 system-ui,sans-serif}
body{display:flex;flex-direction:column;height:100dvh}a{color:#8ab4ff}
select,button,input[type=text]{font:inherit;background:#222733;color:#fff;border:1px solid #4a5060;border-radius:5px;padding:4px 9px}
input[type=text]{width:5.2em}
header,footer{padding:6px 12px;display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center}
#stage{position:relative;flex:1;min-height:200px;background:radial-gradient(ellipse at 50% 45%,#1a2236 0%,#0b0e18 55%,#05060a 100%)}
canvas{position:absolute;inset:0;width:100%;height:100%;display:block;touch-action:pinch-zoom;cursor:grab}
#title{position:absolute;left:0;right:0;top:8px;text-align:center;font-size:26px;pointer-events:none;text-shadow:0 0 8px #000}
#title sup{font-size:.55em}#title .dim{opacity:.38}
#sub{position:absolute;left:8px;right:8px;top:44px;text-align:center;font-size:11.5px;color:#aab;pointer-events:none}
#ours{position:absolute;left:8px;right:8px;bottom:6px;text-align:center;font-size:11px;color:#ffcf8a;pointer-events:none;text-shadow:0 0 4px #000}
.sw{display:inline-block;width:9px;height:9px;border-radius:5px;margin:0 3px 0 8px}
#scrub{flex:1 1 160px}
.clean header,.clean footer{display:none}
</style></head><body>
<header><b>Morph</b>
<label>tour <select id="tour"></select></label>
<span><input type="text" id="from" list="ids" aria-label="from nuclide"> → <input type="text" id="to" list="ids" aria-label="to nuclide"> <button id="go">morph</button></span>
<datalist id="ids"></datalist>
<a href="3d.html">3D</a> <a href="index.html">poster</a></header>
<div id="stage"><canvas id="c"></canvas><div id="title"></div><div id="sub"></div>
<div id="ours">OURS · artistic, approximate animation · only the end states are placements; the motion is not a nuclear simulation · UNRATIFIED<br><span class="sw" style="background:#e8924a"></span>proton<span class="sw" style="background:#86aee6"></span>neutron</div></div>
<footer><button id="prev" aria-label="previous">⏮</button><button id="play">pause</button><button id="next" aria-label="next">⏭</button>
<input type="range" id="scrub" min="0" max="1" step="0.0005" value="0" aria-label="scrub">
<label>speed <input type="range" id="speed" min="0.2" max="3" step="0.1" value="1"></label>
<label><input type="checkbox" id="flow" checked> flow tracers</label></footer>
<script src="morph.js"></script>
</body></html>
`;
