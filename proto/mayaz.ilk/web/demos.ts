#!/usr/bin/env bun
// Drive both demos in a real headless browser through their ?selftest=1 hooks and print what they showed:
// repeated decisions on one loaded model, a refused input, hostile text kept as text, a missing-weights error, and
// an explicit engine. A smoke run for the demos, not evidence (that is test.ts).
//
//   bun proto/mayaz.ilk/web/demos.ts [--browser chromium]
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { serve } from "./serve.ts";

const args = process.argv.slice(2);
const i = args.indexOf("--browser");
const browser = i >= 0 ? args[i + 1] : process.env.MAYAZ_BROWSER ?? "chromium";
let resolveReport: (r: any) => void = () => {};
const server = serve(0, (r) => resolveReport(r));

async function visit(page: string): Promise<any> {
  const got = new Promise((r) => { resolveReport = r; });
  const profile = mkdtempSync(join(tmpdir(), "mayaz-demo-"));
  const url = `http://127.0.0.1:${server.port}/mayaz.ilk/web/${page}`;
  const proc = Bun.spawn([browser, "--headless=new", `--user-data-dir=${profile}`, "--no-first-run", "--window-size=390,844", url],
    { stdout: "ignore", stderr: "ignore" });
  const r = await Promise.race([got, Bun.sleep(300_000).then(() => ({ error: "timeout" }))]);
  proc.kill();
  await proc.exited;
  rmSync(profile, { recursive: true, force: true });
  console.log(`\n== ${page}\n${JSON.stringify(r, null, 1)}`);
  return r;
}

const fails: string[] = [];
const d = await visit("decide.html?selftest=1");
if (d.error || d.outputs?.length !== 4 || !d.outputs[0].startsWith("Draft answer: billing") || !d.outputs[3].includes("bad-input"))
  fails.push("decide");
const t = await visit("triage.html?selftest=1");
if (t.error || !t.first?.includes("## Billing") || t.injected !== 0 || !t.second?.includes("<img src=x")) fails.push("triage");
const m = await visit("decide.html?selftest=1&weights=../../golden/missing.f32");
if (m.error !== "asset-missing" || !m.shown?.includes("missing.f32")) fails.push("missing weights");
server.stop(true);
console.log(fails.length ? `\nFAILED: ${fails.join(", ")}` : "\nALL PASS: decide, triage, missing weights");
process.exit(fails.length ? 1 : 0);
