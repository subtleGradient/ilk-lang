// Record the /live simulation as video for a phone, frame by frame at a fixed time step (so a slow machine only
// records slowly): 4He kicked and shaken with the noise slider, then 12C in the free camera and from one knot's own
// frame (tap a knot), with 64 copies running for the spread plot. Needs a running server and ffmpeg; run it on tosh (not gold):
//   tools/ilk-remote tosh --lane live-check -- sh -c "... bun server.ts serve & ... bun record-live.ts out.mp4 http://127.0.0.1:PORT/"  (README: Live simulation)
import { mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { launch } from "./cdp";

const out = process.argv[2] ?? join(import.meta.dir, "snapshots", "live-tour.mp4");
const BASE = process.argv[3] ?? "http://127.0.0.1:8793/";
const FPS = 30;
mkdirSync(dirname(out), { recursive: true });
const codec = out.endsWith(".webm") ? ["-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "34", "-row-mt", "1"]
  : ["-c:v", "libx264", "-crf", "22", "-preset", "medium", "-movflags", "+faststart"];

type Act = [number, string, string?]; // [second, js, caption]
const clips: { url: string; seconds: number; acts: Act[] }[] = [
  { url: "live/4He?noise=0.3&kstr=1.6&replicas=64", seconds: 14, acts: [
    [0, "", "⁴He: four trefoils, jiggling a little (noise)"],
    [3, "live.kick(0)", "long-press a knot: it gets a random kick"],
    [7, "live.kick(2)", "the others turn in response"],
    [10, "document.querySelector('#noise').value = 0.9", "noise up: everything jiggles at once"],
  ] },
  // the same nucleus twice: first in the free camera, then from one knot's own frame
  { url: "live/12C?noise=0.3&kstr=1.6&replicas=64", seconds: 32, acts: [
    [0, "", "¹²C in the free camera (the centre of the nucleus)"],
    [3, "live.kick(3)", "one kick"],
    [8, "live.kick(7)", "and another: the nucleus answers as a whole"],
    [12, "live.selectFrame(3)", "tap a knot: the camera rides it, and it stands still"],
    [18, "live.kick(7)", "same nucleus, seen from knot 3: the others orbit and turn round it"],
    [24, "document.querySelector('#noise').value = 1", "noise at maximum: the knot you stand on stays steady"],
    [29, "live.selectFrame(-1); document.querySelector('#noise').value = 0.3", "tap it again: back to the free camera"],
  ] },
];

const browser = await launch(["--use-angle=vulkan", "--enable-features=Vulkan", "--enable-unsafe-webgpu", "--ignore-gpu-blocklist", "--hide-scrollbars"]);
try {
  const ffmpeg = Bun.spawn(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-i", "-", "-pix_fmt", "yuv420p", ...codec, out],
    { stdin: "pipe", stdout: "inherit", stderr: "inherit" });
  let total = 0;
  for (const clip of clips) {
    const tab = await browser.openTab();
    await tab.send("Page.bringToFront");
    await tab.send("Emulation.setDeviceMetricsOverride", { width: 405, height: 720, deviceScaleFactor: 2, mobile: false });
    await tab.send("Page.navigate", { url: `${BASE}${clip.url}&record=1` });
    await tab.until("!!window.step && !!window.live?.ready", "the recorder page");
    if (await tab.js("live.stats.engine") !== "WebGPU") console.log("note: no WebGPU here, recording the CPU engine");
    for (let i = 0; i < 4000 && (await tab.js("live.relaxing()")) > 0; i++) await tab.js("step(0)");
    const frames = clip.seconds * FPS;
    for (let i = 0; i < frames; i++) {
      for (const [t, js, text] of clip.acts) if (i === Math.round(t * FPS)) { if (js) await tab.js(js); if (text) await tab.js(`live.note(${JSON.stringify(text)})`); }
      await tab.js(`step(${1 / FPS})`);
      const { data } = await tab.send("Page.captureScreenshot", { format: "jpeg", quality: 92 });
      ffmpeg.stdin.write(Buffer.from(data, "base64"));
      await ffmpeg.stdin.flush();
    }
    total += frames;
    if (tab.errors.length) throw new Error(tab.errors.join(" | "));
    await tab.close();
  }
  ffmpeg.stdin.end();
  if ((await ffmpeg.exited) !== 0) throw new Error("ffmpeg failed");
  console.log(`wrote ${out}: ${total} frames, ${(Bun.file(out).size / 1e6).toFixed(1)} MB`);
} finally {
  await browser.close();
}
