// Headless Chromium over the DevTools protocol, with no npm dependencies (check.ts, glyphs.ts).
import { existsSync, mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

export async function launch(flags: string[]) {
  const profile = mkdtempSync(join(tmpdir(), "wallchart-"));
  const chrome = Bun.spawn([process.env.CHROMIUM ?? "/usr/bin/chromium", "--headless=new", "--remote-debugging-port=0",
    `--user-data-dir=${profile}`, ...flags, "about:blank"], { stdout: "ignore", stderr: "ignore" });
  // /usr/bin/chromium may be a wrapper script: killing it leaves the real browser running, so end by profile too
  const close = async () => { chrome.kill(); await chrome.exited; Bun.spawnSync(["pkill", "-f", `--user-data-dir=${profile}`]); rmSync(profile, { recursive: true, force: true }); };
  const portFile = join(profile, "DevToolsActivePort");
  for (let i = 0; !existsSync(portFile) || !readFileSync(portFile, "utf8").includes("\n"); i++) {
    if (i > 300 || chrome.exitCode !== null) { await close(); throw new Error("Chromium did not start"); }
    await Bun.sleep(100);
  }
  const port = readFileSync(portFile, "utf8").split("\n")[0];

  async function openTab() {
    const target = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: "PUT" })).json();
    const ws = new WebSocket(target.webSocketDebuggerUrl);
    await new Promise((ok) => (ws.onopen = ok));
    let id = 0;
    const waiting = new Map<number, (v: any) => void>(), errors: string[] = [];
    ws.onmessage = (m) => {
      const d = JSON.parse(String(m.data));
      if (d.method === "Runtime.exceptionThrown") errors.push(d.params.exceptionDetails.exception?.description ?? d.params.exceptionDetails.text);
      if (d.method === "Runtime.consoleAPICalled" && d.params.type === "error") errors.push(d.params.args.map((a: any) => a.value ?? a.description).join(" "));
      if (d.method === "Log.entryAdded" && d.params.entry.level === "error") errors.push(`${d.params.entry.text} ${d.params.entry.url ?? ""}`);
      if (d.id) waiting.get(d.id)?.(d);
    };
    const send = (method: string, params: object = {}) => new Promise<any>((ok, fail) => {
      waiting.set(++id, (d) => (d.error ? fail(new Error(`${method}: ${d.error.message}`)) : ok(d.result)));
      ws.send(JSON.stringify({ id, method, params }));
    });
    await send("Runtime.enable");
    await send("Log.enable");
    await send("Page.enable");
    // a page that is in the middle of navigating answers "Inspected target navigated or closed": ask again a moment later
    const js = async (expression: string) => {
      for (let i = 0; ; i++) {
        try { return (await send("Runtime.evaluate", { expression, returnByValue: true })).result.value; }
        catch (e) { if (i >= 8 || !/navigated or closed|Cannot find context/.test(String(e))) throw e; await Bun.sleep(250); }
      }
    };
    const until = async (expression: string, what: string) => {
      for (let i = 0; i < 150; i++) { if (await js(expression)) return; await Bun.sleep(100); }
      throw new Error(`timed out waiting for ${what}${errors.length ? `: ${errors.join(" | ")}` : ""}`);
    };
    const shot = async (path: string, clip?: { x: number; y: number; width: number; height: number; scale: number }) => {
      await Bun.sleep(1500); // let the big SVG finish rastering
      const { data } = await send("Page.captureScreenshot", { format: "png", ...(clip ? { clip, captureBeyondViewport: true } : {}) });
      await Bun.write(path, Buffer.from(data, "base64"));
      console.log(`  shot ${path}`);
    };
    const close = async () => { await fetch(`http://127.0.0.1:${port}/json/close/${target.id}`); ws.close(); };
    return { send, js, until, shot, close, errors };
  }
  return { openTab, close };
}
