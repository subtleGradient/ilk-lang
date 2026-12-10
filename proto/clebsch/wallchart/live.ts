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
// r2 = superseded: relaxation moved ⁴He and the others far from his placement into a compact clump (Binyamin, 2026-12-09), so /live no
// longer starts from a relaxed state. The r1 files are kept in data/live-relaxed but are not served; relaxing is an opt-in on the page.
export const RELAX_VERSION = "spec-d1+dyn:pauli1-kw2000-g2.0-r2-superseded";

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

/** His own ansatz modes (SPEC draft 2 section 10; dynamics/receipts/*_ansatz.json): ⁴He so far. Nothing for the other nuclides. */
const ANSATZ: Record<string, string> = { "nuc-2-2": "he4_ansatz.json" };
export function ansatzText(card: string): string | undefined {
  const file = ANSATZ[card] && join(import.meta.dir, "dynamics", "receipts", ANSATZ[card]);
  if (!file || !existsSync(file)) return undefined;
  const m = JSON.parse(readFileSync(file, "utf8")).ansatz_modes;
  return m ? JSON.stringify({ about: m.about, knots_converged: m.knots_converged, modes: m.modes.map((x: any) => ({ omega2: x.omega2, hbar_omega_MeV: x.hbar_omega_MeV, vec: x.vec })) }) : undefined;
}

const sup = (id: string) => id.replace(/^(\d+)/, "<sup>$1</sup>");
const esc = (s: string) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]!);

/** The page is a file read at each request (live.page.html), like the scripts it loads, so that the HTML and the scripts
 *  are always from the same state of the files: a service that was started before an edit cannot serve old HTML to new code. */
export const LIVE_PAGE = join(import.meta.dir, "live.page.html");
export function livePage(nuc: Nucleus): string {
  const paper = available(true).map((e) => e[0]);
  const payload = JSON.stringify({ nuc, paper, version: RELAX_VERSION }).replace(/</g, "\\u003c");
  return readFileSync(LIVE_PAGE, "utf8").replaceAll("{{idsup}}", sup(esc(nuc.id))).replaceAll("{{id}}", esc(nuc.id)).replace("{{payload}}", () => payload);
}
