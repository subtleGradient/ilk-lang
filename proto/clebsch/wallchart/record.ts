// Record a /morph tour as video for a phone, frame by frame at a fixed time step (so a slow machine only records
// slowly). Needs a running server and ffmpeg; run in gold's GPU slot:
//   GOLD_SLOT_GPU=1 ../../../tools/gold-slot bun record.ts [QUERY] [OUT.mp4|.webm|.webp] [BASE_URL]
import { mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { launch } from "./cdp";

const query = process.argv[2] ?? "tour=1H,2H,3He,4He,6Li,7Li,9Be,10B,12C,16O";
const out = process.argv[3] ?? join(import.meta.dir, "snapshots", "morph-tour.mp4");
const BASE = process.argv[4] ?? "http://127.0.0.1:8793/";
const FPS = 30;
mkdirSync(dirname(out), { recursive: true });

const codec = out.endsWith(".webm") ? ["-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "34", "-row-mt", "1"]
  : out.endsWith(".webp") ? ["-vf", "fps=15,scale=480:-2", "-c:v", "libwebp_anim", "-loop", "0", "-q:v", "65"]
  : ["-c:v", "libx264", "-crf", "22", "-preset", "medium", "-movflags", "+faststart"];

const browser = await launch(["--use-angle=vulkan", "--enable-features=Vulkan", "--ignore-gpu-blocklist", "--hide-scrollbars"]);
try {
  const tab = await browser.openTab();
  await tab.send("Page.bringToFront");
  await tab.send("Emulation.setDeviceMetricsOverride", { width: 405, height: 720, deviceScaleFactor: 2, mobile: false });
  await tab.send("Page.navigate", { url: `${BASE}morph?${query}&record=1` });
  await tab.until("!!window.step && !!window.morph", "the recorder page");
  const frames = Math.round((await tab.js("morph.total()")) * FPS);
  const ffmpeg = Bun.spawn(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-i", "-", "-pix_fmt", "yuv420p", ...codec, out],
    { stdin: "pipe", stdout: "inherit", stderr: "inherit" });
  for (let i = 0; i < frames; i++) {
    await tab.js(`step(${i ? 1 / FPS : 0})`);
    const { data } = await tab.send("Page.captureScreenshot", { format: "jpeg", quality: 92 });
    ffmpeg.stdin.write(Buffer.from(data, "base64"));
    await ffmpeg.stdin.flush();
    if (i % 150 === 0) console.log(`frame ${i}/${frames}`);
  }
  ffmpeg.stdin.end();
  if ((await ffmpeg.exited) !== 0) throw new Error("ffmpeg failed");
  if (tab.errors.length) throw new Error(tab.errors.join(" | "));
  console.log(`wrote ${out}: ${frames} frames, ${(Bun.file(out).size / 1e6).toFixed(1)} MB`);
} finally {
  await browser.close();
}
