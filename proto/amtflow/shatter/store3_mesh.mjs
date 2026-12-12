// Consume a disposable Python-written STORE3 preview through the actual fetch reader.
import { readFile } from "node:fs/promises";
import { pathToFileURL } from "node:url";
import { createHash, webcrypto } from "node:crypto";
import assert from "node:assert/strict";

globalThis.crypto ??= webcrypto;
const src = await readFile(new URL("../../amtstream/amtstream.js", import.meta.url));
const { openRun } = await import(`data:text/javascript;base64,${src.toString("base64")}`);
const run = await openRun(pathToFileURL(process.argv[2]).href, {
  fetch: async url => new Response(await readFile(new URL(url))), verify: true,
});
const digest = createHash("sha256");
const samples = run.select({ kind: "mesh", name: "seams" });
assert.equal(samples.filter(r => r.parts.faces).length, 1);
for (const r of samples) {
  const m = await run.mesh(r);
  assert.deepEqual(m.attrNames, ["vx", "vy", "vz"]);
  assert.equal(m.epoch, samples[0].seq);
  assert.equal(m.step, r.step);
  assert.equal(m.t, r.t);
  for (const a of [m.verts, m.faces, m.attrs]) digest.update(a);
}
assert.equal(digest.digest("hex"), process.argv[3]);
console.log(`JS mesh: ${samples.length} samples exact`);
