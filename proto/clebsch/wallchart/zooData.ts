// Reading the trefoil zoo (zoo.py): its index data/zoo/best.json, one shape file per nuclide, and the record of
// what the poster's zoo pictures were captured from. Shapes are read one at a time, never all at once (~92 MB).
import { existsSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

export const ZOO_DIR = process.env.ZOO_DIR ?? join(import.meta.dir, "data", "zoo");
export const ZOO_INDEX = join(ZOO_DIR, "best.json");
export const GLYPHS = process.env.GLYPH_DIR ?? join(import.meta.dir, "glyphs");
export const ZOO_GLYPHS = join(GLYPHS, "zoo");
export const ZOO_MANIFEST = join(ZOO_GLYPHS, "manifest.json");

export interface ZooEntry { card_id: string; Z: number; N: number; A: number; energy: number; round: number; how: string; file: string; sha256_16: string }
export interface Banner { round: number; improved: number; pct_vs_prev: number | null; pct_vs_round0: number | null; n_nuclides: number }
export interface ZooIndex {
  round: number; improved_this_round: number; n_nuclides: number; curve: unknown; nuclides: ZooEntry[];
  energy_change: { pct_vs_prev: number | null; pct_vs_round0: number | null; definition: string };
}
/** Overall shape (shape.ts): semi-axes fm, β₂, γ in degrees, rms radius fm. */
export interface Overall { axes: [number, number, number]; beta: number; gamma: number; rms: number }
/** What the pictures show. `history` is one [round, energy, shape] per shape this nuclide has been pictured with. */
export interface ZooManifest {
  key: string; time: string; banner: Banner;
  cards: Record<string, {
    hash: string; round: number; energy: number; A: number; shape: Overall;
    e0: number | null;   // energy in round 0
    d1: number | null;   // % lower in the latest round than in the one before (of the earlier value)
    history: [number, number, Overall][];
  }>;
}

function memoised<T>(path: string, make: (text: string) => T) {
  let hit: { mtime: number; value: T } | undefined;
  return (): T | undefined => {
    try {
      const mtime = statSync(path).mtimeMs;
      if (hit?.mtime !== mtime) hit = { mtime, value: make(readFileSync(path, "utf8")) };
    } catch (e: any) {
      if (e?.code === "ENOENT") return undefined;
      console.error(`${path} unreadable: ${e}`);
    }
    return hit?.value;
  };
}

export const zooIndex = memoised(ZOO_INDEX, (text) => {
  const doc = JSON.parse(text) as ZooIndex;
  return { ...doc, byCard: new Map(doc.nuclides.map((e) => [e.card_id, e])) };
});
export const zooManifest = memoised(ZOO_MANIFEST, (text) => JSON.parse(text) as ZooManifest);

/** The raw text of one nuclide's shape file. */
export function zooShapeText(card: string): string | undefined {
  if (!/^nuc-\d+-\d+$/.test(card)) return undefined;
  const p = join(ZOO_DIR, "best", `${card}.json`);
  return existsSync(p) ? readFileSync(p, "utf8") : undefined;
}

/** Best energies of one archived round, by card. */
export function roundEnergies(round: number): Map<string, number> {
  try {
    const doc = JSON.parse(readFileSync(join(ZOO_DIR, `round-${String(round).padStart(3, "0")}.json`), "utf8")) as ZooIndex;
    return new Map(doc.nuclides.map((e) => [e.card_id, e.energy]));
  } catch { return new Map(); }
}

export const historyName = (card: string, round: number) => `${card}-r${String(round).padStart(3, "0")}.webp`;
