// Custody test: the inks that show values must not depend on any holdout or lockbox value.
//   bun custody.ts        exit 0 when they do not
import { RESERVED, painter } from "./cell";
import { nuclides, plateIds, platesFor, residuals, splits } from "./data";

const { split } = splits();
const reserved = nuclides().list.filter((q) => split[q.id] === "holdout" || split[q.id] === "lockbox");
let failures = 0;
const check = (ok: boolean, what: string) => { console.log(`${ok ? "ok  " : "FAIL"} ${what}`); if (!ok) failures++; };

// A plate is on the A axis when platesFor says so; those pick their square from the judge's projection.
const aAxis = new Set(platesFor(nuclides().list[0]).filter((p) => p.axes === "A").map((p) => p.id));

// Render, then overwrite every reserved measurement and render again: the pages must be byte-identical.
// Each pass runs in its own process, so nothing computed from the real values is cached into the second.
const inks = ["ba", ...plateIds().filter((p) => !aAxis.has(p)).map((p) => `residual-${p}`)];
if (process.argv[2] === "render") {
  if (process.argv[3] === "scrambled") reserved.forEach((q, i) => (q.ba = 1000 + ((i * 7919) % 7800)));
  const { chart } = await import("./poster");
  const out: Record<string, string> = {};
  for (const c of inks) {
    const [ink, plate] = c === "ba" ? ["ba", ""] : ["residual", c.slice(9)];
    out[c] = Bun.hash(chart(ink as "ba" | "residual", plate)).toString();
  }
  console.log(JSON.stringify(out));
  process.exit(0);
}

check(reserved.length > 500, `${reserved.length} reserved squares on the poster`);
for (const ink of ["ba", "residual"] as const)
  for (const plate of ink === "ba" ? [""] : plateIds()) {
    const paint = painter(ink, plate);
    const bad = reserved.filter((q) => paint(q) !== RESERVED).length;
    const leaked = plate ? reserved.filter((q) => residuals(plate).res.has(q.id) || residuals(plate).inFit.has(q.id)).length : 0;
    if (bad || leaked) check(false, `${ink} ${plate}: ${bad} reserved squares not hatched, ${leaked} with a residual or fit dot`);
  }
check(failures === 0, `every reserved square is hatched in ba and in all ${plateIds().length} residual inks, with no residual or fit dot`);

const run = (mode: string) => {
  const p = Bun.spawnSync([process.execPath, import.meta.path, "render", mode]);
  if (!p.success) throw new Error(p.stderr.toString());
  return JSON.parse(p.stdout.toString()) as Record<string, string>;
};
const real = run("real"), scrambled = run("scrambled");
const differ = inks.filter((c) => real[c] !== scrambled[c]);
check(!differ.length, `${inks.length} charts are byte-identical after scrambling all reserved B/A ${differ.join(" ")}`);
console.log(`not scrambled: ${aAxis.size} A-axis plates (see README.md, "Held-out values")`);
process.exit(failures ? 1 : 0);
