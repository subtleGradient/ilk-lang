// /live/<nuclide>: a real-time, interactive simulation of the nucleus's trefoils: kick one, watch the others turn.
// OURS: artistic and approximate (see the MODEL block of live.client.js). The page embeds the nucleus (the same
// placement as /morph: the paper's default architecture where there is one, else the zoo search's shape).
//   /live/4He             one nucleus; ?cpu=1 forces the CPU engine, ?replicas=256 asks for an ensemble
import { createHash } from "node:crypto";
import { existsSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { ASSEMBLIES } from "./viewer3d";
import { available, nucleus, type Nucleus } from "./morph";
import { zooIndex } from "./zooData";

export const LIVE_CLIENT = join(import.meta.dir, "live.client.js");
export const LIVE_SIM = join(import.meta.dir, "live.sim.js");
export const LIVE_WORKER = join(import.meta.dir, "live.worker.js");
/** Version of the relaxed placements (relax_cache.py, data/live-relaxed/). Bump it when dynamics/dyn.py changes the model. */
export const RELAX_VERSION = "spec-d1+dyn:pauli1-kw2000-g2.0-r1";

export const RELAXED_DIR = process.env.LIVE_RELAXED ?? join(import.meta.dir, "data", "live-relaxed");
let paperHash: { mtime: number; hash: string } | undefined;
/** The relaxed placement of a nuclide (relax_cache.py), if its file exists and was made from the placement and model in use now. */
export function relaxedText(card: string): string | undefined {
  const m = card.match(/^nuc-(\d+)-(\d+)$/);
  const file = m && join(RELAXED_DIR, `${card}.json`);
  if (!m || !existsSync(file)) return undefined;
  const nuc = nucleus(+m[1], +m[2]);
  if (!nuc) return undefined;
  let hash: string | undefined;
  if (nuc.source === "paper") {
    const mtime = statSync(ASSEMBLIES).mtimeMs;
    if (paperHash?.mtime !== mtime) paperHash = { mtime, hash: createHash("sha256").update(readFileSync(ASSEMBLIES)).digest("hex").slice(0, 16) };
    hash = paperHash.hash;
  } else hash = zooIndex()?.byCard.get(card)?.sha256_16;
  const text = readFileSync(file, "utf8");
  return hash && JSON.parse(text).key === `${RELAX_VERSION}:${nuc.source}:${hash}` ? text : undefined;
}

const sup = (id: string) => id.replace(/^(\d+)/, "<sup>$1</sup>");
const esc = (s: string) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]!);

export function livePage(nuc: Nucleus): string {
  const light = available(true).filter((e) => e[1] + e[2] <= 16).map((e) => e[0]);
  const paper = available(true).map((e) => e[0]);
  const payload = JSON.stringify({ nuc, light, paper, version: RELAX_VERSION }).replace(/</g, "\\u003c");
  return `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(nuc.id)} live · Chart of the Nuclides</title>
<style>
html,body{margin:0;height:100%;background:#07090f;color:#e8e8ea;font:14px/1.4 system-ui,sans-serif}
body{display:flex;flex-direction:column;height:100dvh}a{color:#8ab4ff}
select,button,input[type=text]{font:inherit;background:#222733;color:#fff;border:1px solid #4a5060;border-radius:5px;padding:4px 9px}
input[type=text]{width:5.4em}button{cursor:pointer}button:active{background:#39425a}
header,footer{padding:5px 12px;display:flex;flex-wrap:wrap;gap:5px 12px;align-items:center}
header b{font-size:16px}
#stage{position:relative;flex:1;min-height:200px;background:radial-gradient(ellipse at 50% 45%,#1a2236 0%,#0b0e18 55%,#05060a 100%)}
canvas#c{position:absolute;inset:0;width:100%;height:100%;display:block;touch-action:pinch-zoom;cursor:grab}
#hud{position:absolute;left:8px;top:6px;font:12px/1.45 ui-monospace,monospace;color:#cbd3e6;pointer-events:none;text-shadow:0 0 4px #000;max-width:62%}
#hud .big{font:26px/1.1 system-ui,sans-serif;color:#fff}#hud .big sup{font-size:.55em}
#startinfo{color:#9fd3a8;margin-top:3px}#relaxbar{margin-top:3px;color:#ffd08a}#prog{width:120px;height:8px;vertical-align:middle}
#hud .pos{color:#ff9d6e}#hud .neg{color:#6ee0ff}
#plot{position:absolute;right:6px;top:6px;width:200px;height:116px;background:#0a0e1acc;border:1px solid #2a3350;border-radius:5px;pointer-events:none}
#ours{position:absolute;left:8px;right:8px;bottom:5px;text-align:center;font-size:11px;color:#ffcf8a;pointer-events:none;text-shadow:0 0 4px #000}
#note{position:absolute;left:10px;right:10px;bottom:46px;text-align:center;font-size:17px;color:#fff;pointer-events:none;text-shadow:0 0 6px #000,0 0 3px #000}
#msg{position:absolute;left:0;right:0;top:46%;text-align:center;color:#ffb3b3;pointer-events:none}
label{white-space:nowrap}.v{font:11px ui-monospace,monospace;color:#9aa;display:inline-block;min-width:4.2em}input[type=range]{width:96px;vertical-align:middle}
.sw{display:inline-block;width:9px;height:9px;border-radius:5px;margin:0 3px 0 8px}
@media (max-width:640px){#plot{width:150px;height:90px}#hud{font-size:11px;max-width:56%}#hud .big{font-size:21px}input[type=range]{width:78px}}
.clean header,.clean footer{display:none}.clean #note{bottom:96px;font-size:16px}
</style></head><body>
<header><b>Live</b>
<select id="nuc" aria-label="nuclide"></select>
<span><input type="text" id="other" list="ids" placeholder="other…" aria-label="other nuclide"> <button id="go">go</button></span><datalist id="ids"></datalist>
<a id="l3d" href="/3d/${esc(nuc.id)}/">3D</a> <a href="/morph?from=${esc(nuc.id)}">morph</a> <a href="/">poster</a></header>
<div id="stage"><canvas id="c"></canvas>
<div id="hud"><div class="big" id="title">${sup(esc(nuc.id))}</div><div id="sub"></div><div id="read"></div><div id="startinfo"></div><div id="relaxbar" style="display:none"><progress id="prog" max="1" value="0"></progress> <span id="proglabel"></span></div></div>
<canvas id="plot" width="400" height="232"></canvas><div id="msg"></div><div id="note"></div>
<div id="ours">OURS · artistic, approximate · model: <b id="model"></b> <a href="#" id="whatis">what is this?</a> · not a nuclear calculation · UNRATIFIED<br><span id="modeltext" style="display:none;color:#ffe2b8"></span><br><span class="sw" style="background:#e8924a"></span>proton<span class="sw" style="background:#86aee6"></span>neutron · spin: <span class="pos">warm tint = +</span> / <span class="neg">cool tint = −</span> about the knot's own axis · beads slide at the spin rate</div></div>
<footer><button id="play">pause</button>
<label>speed <input type="range" id="speed" min="0.1" max="3" step="0.05" value="1"></label>
<label>noise <input type="range" id="noise" min="0" max="1" step="0.01" value="0.35"> <span class="v" id="noise-v"></span></label>
<label>damping <input type="range" id="damp" min="0.05" max="3" step="0.05" value="0.6"> <span class="v" id="damp-v"></span></label>
<label>gears <input type="range" id="gear" min="0" max="12" step="0.25" value="6"> <span class="v" id="gear-v"></span></label>
<label>kick <input type="range" id="kstr" min="0.2" max="3" step="0.1" value="1"> <span class="v" id="kstr-v"></span></label>
<button id="kall">kick all</button><button id="reset">reset</button>
<label>model <select id="model-sel"></select></label>
<label>copies <select id="reps"></select></label>
<label><input type="checkbox" id="links" checked> contacts</label>
<span id="hint" style="color:#9aa">tap or click a knot to kick it · drag to orbit · pinch to zoom</span></footer>
<script>window.LIVE = ${payload};</script>
<script src="/live.sim.js"></script>
<script src="/live.js"></script>
</body></html>
`;
}
