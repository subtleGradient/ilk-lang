#!/usr/bin/env bun
// Run test.html in a real headless browser and keep its report as browser evidence.
//
//   bun proto/mayaz.ilk/web/test.ts [--quick] [--engines wasm,wasm-simd128,webgpu] [--browser /usr/bin/chromium] [--no-save]
//                                   [--gpu-flags "..."] [--swiftshader] [--tag NAME]
//
// WebGPU in headless Chromium on Linux needs flags: by default, when the engines include webgpu, the browser gets
// GPU_FLAGS (Vulkan WebGPU backend; on Asahi this reaches Mesa's Honeykrisp driver). --gpu-flags "" runs without them
// (then Chromium offers no adapter, or SwiftShader, and the webgpu engine refuses it: the unsupported-GPU case).
//
// Serves proto/ on localhost, starts the browser with a throwaway profile, waits for the page's POST to /__report,
// adds the host and browser identity, and writes evidence/<date>-<host>-<browser>.json (unless --no-save).
// Exit status 0 only if every check passed. Not `ilk check`: this evidence never enters proto/ledger.json.
import { mkdtempSync, rmSync, writeFileSync, mkdirSync, readFileSync } from "node:fs";
import { tmpdir, hostname, platform, arch, release, cpus, totalmem, loadavg } from "node:os";
import { join } from "node:path";
import { serve } from "./serve.ts";

const args = process.argv.slice(2);
const opt = (k: string) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : undefined; };
const browser = opt("--browser") ?? process.env.MAYAZ_BROWSER ?? "chromium";
const engines = opt("--engines") ?? "wasm,wasm-simd128";
const quick = args.includes("--quick");
const timeoutS = Number(opt("--timeout") ?? 900);
const GPU_FLAGS = "--enable-unsafe-webgpu --enable-features=Vulkan --use-angle=vulkan --enable-webgpu-developer-features";
const gpuFlags = (opt("--gpu-flags") ?? (engines.split(",").includes("webgpu") ? GPU_FLAGS : "")).split(" ").filter(Boolean);
const tag = opt("--tag") ?? ((engines === "wasm,wasm-simd128" ? "" : engines.replace(/,/g, "+")) +
  (args.includes("--swiftshader") ? "-swiftshader" : ""));

let report: any;
const got = new Promise<void>((done) => {
  const s = serve(0, (r) => { report = r; done(); });
  (globalThis as any).server = s;
});
const server = (globalThis as any).server;
const swiftshader = args.includes("--swiftshader");   // the webgpu engine may take SwiftShader (a software adapter)
const url = `http://127.0.0.1:${server.port}/mayaz.ilk/web/test.html?engines=${engines}${quick ? "&quick=1" : ""}${swiftshader ? "&swiftshader=1" : ""}`;
const profile = mkdtempSync(join(tmpdir(), "mayaz-web-"));
const version = Bun.spawnSync([browser, "--version"]).stdout.toString().trim();
console.log(`${version} → ${url}`);
const proc = Bun.spawn([browser, "--headless=new", `--user-data-dir=${profile}`, "--no-first-run", "--no-default-browser-check",
  "--disable-extensions", "--enable-logging=stderr", "--v=0", ...gpuFlags, url], { stdout: "ignore", stderr: "pipe" });
const consoleLines: string[] = [];
(async () => {
  for await (const chunk of proc.stderr) for (const l of new TextDecoder().decode(chunk).split("\n"))
    if (l.includes("CONSOLE")) { const m = l.match(/"(.*)", source/); console.log("  " + (m ? m[1] : l)); consoleLines.push(l); }
})();
const timer = setTimeout(() => { console.error(`no report after ${timeoutS} s`); proc.kill(); process.exit(2); }, timeoutS * 1000);
await got;
clearTimeout(timer);
proc.kill();
await proc.exited;
server.stop(true);
rmSync(profile, { recursive: true, force: true });

const host = hostname();
let model = "";
try { model = readFileSync("/proc/device-tree/model", "utf8").replace(/\0/g, ""); } catch {}
report.runner = { browserCommand: browser, browserVersion: version, url, quick, gpuFlags, loadavg: loadavg() };
report.host = { hostname: host, platform: platform(), arch: arch(), kernel: release(), cpu: cpus()[0]?.model, cores: cpus().length,
  memBytes: totalmem(), model };
for (const c of report.checks) if (!c.pass) console.log(`FAIL ${c.name}: ${c.fails.join("; ")}`);
console.log(`${report.pass ? "ALL PASS" : "FAILED"}: ${report.checks.filter((c: any) => c.pass).length}/${report.checks.length} checks`);
if (!args.includes("--no-save")) {
  const dir = join(import.meta.dir, "evidence");
  mkdirSync(dir, { recursive: true });
  const name = `${report.started.slice(0, 10)}-${host}-${version.split(" ")[0].toLowerCase()}${tag ? `-${tag}` : ""}${quick ? "-quick" : ""}.json`;
  writeFileSync(join(dir, name), JSON.stringify(report, null, 1) + "\n");
  console.log(`evidence: ${join("proto/mayaz.ilk/web/evidence", name)}`);
}
process.exit(report.pass ? 0 : 1);
