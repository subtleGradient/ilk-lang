// The /live checks of check.ts, also runnable alone (the whole of check.ts needs the data of the poster and a machine for
// its frame-rate tests; this needs only the server):
//   bun check-live.ts [BASE_URL] [SHOT_DIR]       (a server must be running: bun server.ts serve)
import { mkdirSync } from "node:fs";
import { join } from "node:path";
import { launch } from "./cdp";

export interface Ctx { BASE: string; SHOTS: string; check: (ok: boolean, what: string) => void; openTab: () => Promise<any> }

export async function liveChecks({ BASE, SHOTS, check, openTab }: Ctx) {
  // ---- /live: the real-time simulation. This browser has no WebGPU adapter, so it runs the CPU fallback
  const lv = await openTab();
  await lv.send("Page.bringToFront");
  await lv.send("Page.navigate", { url: BASE + "live/4He?noise=0&kstr=3&relax=1&model=spec" });
  await lv.until("window.live?.ready && live.relaxing() === 0 && live.stats.steps > 10", "/live to relax and run");
  check(await lv.js("live.stats.engine") === "CPU", `/live/4He runs the CPU fallback without WebGPU (${await lv.js("live.stats.reason")})`);
  check(await lv.js("live.sys().A === 4 && live.stats.model === 'spec'"), "/live/4He has 4 trefoils and runs the SPEC.md model");
  const w = (js: string) => lv.js(`(() => { const ks = live.knots(); return ${js}; })()`);
  const rest = await w("Math.max(...ks.map((k) => Math.hypot(...k.w)))");
  check(rest < 0.01, `after the relaxation, with no noise, nothing turns visibly (largest |w| ${rest.toExponential(1)} c/fm)`);
  const t1 = (await lv.js("live.stats.simTime")) ?? 0;
  // a click on a trefoil (a real mouse event at the knot's place on screen) makes it the reference frame
  // (on a slow machine a frame can take long: wait until the page has drawn with the new camera before aiming at it)
  const drawn = async (n = 3) => { const f0 = await lv.js("live.stats.frames"); await lv.until(`live.stats.frames >= ${f0 + n}`, "frames"); };
  await lv.js("live.camera(0.5, -0.95)");
  await drawn();
  // a knot that is in front at its own place on screen (the click takes the frontmost one under the finger)
  const front = (skip: number, extra = 0.03) => lv.js(`(() => { for (let k = 0; k < live.sys().A; k++) { if (k === ${skip}) continue; const [x, y] = live.screenOf(k); if (live.pick(x, y, ${extra}) === k) return k; } return ${skip === 0 ? 1 : 0}; })()`);
  const kref: number = await front(-1), kother: number = (await front(kref)) as number;
  const [cx, cy] = await lv.js(`live.screenOf(${kref})`);
  for (const type of ["mousePressed", "mouseReleased"]) await lv.send("Input.dispatchMouseEvent", { type, x: cx, y: cy, button: "left", clickCount: 1 });
  await lv.until(`live.frame().ref === ${kref}`, "the click to select a frame");
  check(await lv.js("live.stats.kicks || 0") === 0, "a click on a trefoil makes it the reference frame (and does not kick it)");
  check(new URL(await lv.js("location.href")).searchParams.get("frame") === String(kref), `the frame is in the address (?frame=${kref})`);
  await lv.until("live.frame().beta >= 1", "the blend into the frame");
  // the kick, through the new control
  await lv.js("document.querySelector('#ksel').click()");
  await lv.until("live.stats.kicks >= 1", "'kick selected' to kick");
  check(true, "'kick selected' kicks the reference knot");
  // from its own frame: the knot stays put on screen, in place and in orientation; another knot moves; the flow keeps running
  const samples: any[] = [];
  const clock0 = await lv.js("live.drawTime()");
  for (let k = 0; k < 24; k++) { samples.push(JSON.parse(await lv.js(`JSON.stringify({ p: live.probe(${kref}), o: live.screenOf(${kother}), lab: live.knots()[${kref}].x })`))); await Bun.sleep(90); }
  const spread = (f: (s: any) => number[]) => { const a = samples.map(f); return Math.max(...a[0].map((_: number, i: number) => Math.max(...a.map((r: number[]) => Math.abs(r[i] - a[0][i]))))); };
  const dScreen = spread((s) => s.p.screen), dQ = spread((s) => s.p.q), dOther = spread((s) => s.o), dLab = spread((s) => s.lab);
  check(dScreen < 4 && dLab > 0.2, `the reference knot stays put on screen while the kick carries it ${dLab.toFixed(2)} fm through the lab (moved ${dScreen.toFixed(2)} px)`);
  check(dQ < 0.12, `its orientation in the camera frame stays fixed (changed ${dQ.toFixed(3)})`);
  check(dOther > 2, `another knot moves relative to it (${dOther.toFixed(1)} px)`);
  check(await lv.js("live.drawTime()") > clock0 + 0.05, "the surface flow (the shared shader's clock) keeps running");
  await Bun.sleep(1500);
  check(await lv.js("live.stats.simTime") > t1, "the simulation advances");
  const wn = await w(`live.sys().pairs.filter(([i, j]) => i === ${kref} || j === ${kref}).map(([i, j]) => Math.hypot(...ks[i === ${kref} ? j : i].w))`);
  check(wn.length > 0 && wn.every((x: number) => x > Math.max(4 * rest, 3e-3)), `the kick changes the neighbours' angular velocity (${wn.map((x: number) => x.toFixed(4)).join(", ")} c/fm, from at most ${rest.toExponential(1)})`);
  // a long press on another knot kicks it, and the frame stays
  const kicks0 = await lv.js("live.stats.kicks");
  const klong: number = await front(kref);
  const [lx, ly] = await lv.js(`live.screenOf(${klong})`);
  await lv.send("Input.dispatchMouseEvent", { type: "mousePressed", x: lx, y: ly, button: "left", clickCount: 1 });
  await Bun.sleep(700);
  await lv.send("Input.dispatchMouseEvent", { type: "mouseReleased", x: lx, y: ly, button: "left", clickCount: 1 });
  await Bun.sleep(150);
  check(await lv.js("live.stats.kicks") === kicks0 + 1 && await lv.js("live.frame().ref") === kref, "a long press on a knot kicks it and keeps the frame");
  // an orbit drag (from the reference knot) neither kicks nor lets go
  const [dx0, dy0] = await lv.js(`live.screenOf(${kref})`);
  await lv.send("Input.dispatchMouseEvent", { type: "mousePressed", x: dx0, y: dy0, button: "left", clickCount: 1 });
  await lv.send("Input.dispatchMouseEvent", { type: "mouseMoved", x: dx0 + 60, y: dy0 + 10, button: "left" });
  await lv.send("Input.dispatchMouseEvent", { type: "mouseReleased", x: dx0 + 60, y: dy0 + 10, button: "left", clickCount: 1 });
  await Bun.sleep(200);
  check(await lv.js("live.stats.kicks") === kicks0 + 1 && await lv.js("live.frame().ref") === kref, "dragging to orbit neither kicks nor releases the frame");
  // let go: the free camera button, then the camera is back at the centre of the nucleus, not turned
  await lv.js("document.querySelector('#free').click()");
  await lv.until("live.frame().ref === -1 && live.frame().beta >= 1", "the free camera");
  check(await lv.js("(() => { const f = live.frame(); return Math.abs(f.q[0]) > 0.999999; })()"), "'free camera' returns to the lab frame (no turn)");
  // tapping empty space and tapping the same knot also let go
  await lv.js("live.selectFrame(1)"); await lv.until("live.frame().beta >= 1", "a frame");
  const [ex, ey] = [20, 120];
  for (const type of ["mousePressed", "mouseReleased"]) await lv.send("Input.dispatchMouseEvent", { type, x: ex, y: ey, button: "left", clickCount: 1 });
  await lv.until("live.frame().ref === -1", "empty space to release");
  check(true, "a tap on empty space lets go of the frame");
  // noise makes everything move
  await lv.js("document.querySelector('#reset').click()");
  await lv.js("document.querySelector('#noise').value = 1");
  await Bun.sleep(1500);
  check(await w("ks.every((k) => Math.hypot(...k.w) > 1e-4)"), "the noise slider jiggles every trefoil");
  await lv.shot("check-live-4He.png");
  check(lv.errors.length === 0, `no errors on /live (CPU) ${lv.errors.join(" | ")}`);
  // the placeholder model, a larger nucleus, and the 404
  await lv.send("Page.navigate", { url: BASE + "live/12C?model=placeholder" });
  await lv.until("window.live?.ready && live.stats.steps > 20", "12C placeholder");
  check(await lv.js("live.sys().A === 12 && live.stats.model === 'placeholder'"), "/live/12C?model=placeholder runs the placeholder model");
  check((await fetch(BASE + "live/NoSuchNuclide")).status === 404, "/live/<unknown> is a 404");
  check((await (await fetch(BASE + "live/he4")).text()).includes("window.LIVE"), "/live/he4 is accepted too");
  // phone: a tap kicks, and the browser's own pinch zoom still works
  await lv.send("Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 2, mobile: true });
  await lv.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 5 });
  await lv.send("Page.navigate", { url: BASE + "live/4He?noise=0" });
  await lv.until("window.live?.ready && live.relaxing() === 0 && live.stats.steps > 10", "/live on a phone");
  await lv.js("live.camera(0.5, -0.95)");
  await drawn(4);
  const kt: number = await front(-1, 0.12);
  const [tx, ty] = await lv.js(`live.screenOf(${kt})`);
  const pt = (type: string) => lv.send("Input.dispatchTouchEvent", { type, touchPoints: type === "touchEnd" ? [] : [{ x: tx, y: ty }] });
  await pt("touchStart"); await Bun.sleep(50); await pt("touchEnd");
  await lv.until("live.frame().ref >= 0", "the tap to select a frame");
  check(await lv.js("live.stats.kicks || 0") === 0, "a tap on a trefoil makes it the reference frame on a phone");
  await Bun.sleep(700);
  const ku: number = await front(await lv.js("live.frame().ref"), 0.12);
  const [ux, uy] = await lv.js(`live.screenOf(${ku})`);
  const pu = (type: string) => lv.send("Input.dispatchTouchEvent", { type, touchPoints: type === "touchEnd" ? [] : [{ x: ux, y: uy }] });
  await pu("touchStart"); await Bun.sleep(650); await pu("touchEnd");
  await lv.until("live.stats.kicks >= 1", "the long press to kick");
  check(true, "a long press on a trefoil kicks it on a phone");
  await lv.send("Input.synthesizePinchGesture", { x: 195, y: 400, scaleFactor: 2.5 });
  await Bun.sleep(900);
  check(await lv.js("visualViewport.scale > 1.5"), "pinch zooms /live natively");
  await lv.shot("check-live-phone.png");
  check(lv.errors.length === 0, `no errors on /live (phone) ${lv.errors.join(" | ")}`);
  await lv.close();
  // the links to the simulation
  const has = async (path: string, needle: string) => (await (await fetch(BASE + path)).text()).includes(needle);
  check(await has("nuclide/nuc-6-6/", 'href="../../live/12C"'), "the nuclide page links to /live/12C");
  check(await has("3d/12C/", 'href="/live/12C"'), "the 3D page of 12C links to its simulation");
  check(await has("3d", 'href="/live/4He"'), "/3d links to a simulation");

  // permalink: ?frame=k, and &ownspin=1
  const pl = await openTab();
  await pl.send("Page.navigate", { url: BASE + "live/4He?frame=1&ownspin=1" });
  await pl.until("window.live?.ready && live.frame().ref === 1", "the frame permalink");
  check(await pl.js("live.frame().ownSpin === true && document.querySelector('#ownspin').checked"), "?frame=1&ownspin=1 opens in knot 1's frame with its own spin shown");
  check(pl.errors.length === 0, `no errors with a frame permalink ${pl.errors.join(" | ")}`);
  await pl.close();

  // ---- /live on the GPU, where this machine has WebGPU (software Vulkan or a real GPU); skipped, not failed, where it has none
  const gbrowser = await launch(["--use-angle=vulkan", "--enable-features=Vulkan", "--enable-unsafe-webgpu", "--ignore-gpu-blocklist", "--window-size=1000,700"]);
  try {
    const gt = await gbrowser.openTab();
    await gt.send("Page.bringToFront");
    await gt.send("Page.navigate", { url: BASE + "live/12C?replicas=64&noise=0.5&model=spec" });
    await gt.until("window.live?.ready", "/live with WebGPU flags");
    if (await gt.js("live.stats.engine") !== "WebGPU") console.log(`skip /live GPU checks: no WebGPU here (${await gt.js("live.stats.reason")})`);
    else {
      await gt.until("live.relaxing() === 0 && live.stats.steps > 50", "the GPU simulation");
      check(await gt.js("live.stats.replicas") === 64, "/live runs 64 copies on the GPU");
      await Bun.sleep(2000);
      check(await gt.js("live.stats.ensembleSd") > 0, `the copies differ with noise (lockstep spread ${(await gt.js("live.stats.ensembleSd")).toFixed(3)})`);
      for (const model of ["spec", "placeholder"]) {
        const r = await gt.send("Runtime.evaluate", { expression: `live.selfTest(100, 0.3, '${model}')`, awaitPromise: true, returnByValue: true }).then((x: any) => x.result.value);
        check(r.gpu && r.maxDiff < 2e-3 * r.scale, `the GPU and CPU steps agree for ${model} (max difference ${r.maxDiff?.toExponential(1)} of ${r.scale?.toFixed(1)} after 100 steps)`);
      }
      // the steady camera: at the highest noise the knot you stand on does not shake, though everything else does
      const jt = await gbrowser.openTab();
      await jt.send("Page.navigate", { url: BASE + "live/12C?noise=1&damp=0.3&frame=3&model=spec" });
      await jt.until("window.live?.ready && live.relaxing() === 0 && live.stats.steps > 50 && live.frame().beta >= 1", "the reference frame at high noise");
      await Bun.sleep(800);
      const js: any[] = [];
      for (let k = 0; k < 30; k++) { js.push(JSON.parse(await jt.js("JSON.stringify({ p: live.probe(3), o: live.screenOf(7) })"))); await Bun.sleep(50); }
      const sp = (f: (s: any) => number[]) => { const a = js.map(f); return Math.max(...a[0].map((_: number, i: number) => Math.max(...a.map((r: number[]) => Math.abs(r[i] - a[0][i]))))); };
      const jScreen = sp((s) => s.p.screen), jQ = sp((s) => s.p.q), jOther = sp((s) => s.o);
      check(jScreen < 2 && jQ < 0.1, `at the highest noise the camera on knot 3 stays steady (screen ${jScreen.toFixed(2)} px, orientation ${jQ.toFixed(3)}), while another knot moves ${jOther.toFixed(1)} px`);
      check(jt.errors.length === 0, `no errors in the reference frame ${jt.errors.join(" | ")}`);
      await jt.shot(join(SHOTS, "check-live-frame.png"));
      await jt.close();
      // start-up: the main thread never waits for physics (no long task over 50 ms), from his placement (the default) and with the opt-in relaxation
      const probe = `window.__long = []; new PerformanceObserver((l) => { for (const e of l.getEntries()) window.__long.push([Math.round(e.startTime), Math.round(e.duration)]); }).observe({ type: "longtask", buffered: true });`;
      for (const [what, query] of [["on the GPU, relaxing in the worker (opt-in)", "live/12C?relax=1&cache=0&model=spec"], ["on the CPU fallback, relaxing in the worker (opt-in)", "live/4He?cpu=1&relax=1&cache=0&model=spec"], ["with the default start, his placement", "live/4He"], ["with the default start on the CPU fallback", "live/12C?cpu=1"]]) {
        const st = await gbrowser.openTab();
        await st.send("Page.addScriptToEvaluateOnNewDocument", { source: probe });
        await st.send("Page.navigate", { url: BASE + query });
        await st.until("window.live?.ready", `/live start-up ${what}`);
        let bar = false;
        for (let i = 0; i < 150 && !(await st.js("live.relaxing() === 0 && live.stats.steps > 20")); i++) { if (await st.js("document.getElementById('relaxbar').style.display === 'block'")) bar = true; await Bun.sleep(100); }
        await Bun.sleep(1500);
        const long = await st.js("window.__long");
        check(await st.js("live.relaxing() === 0 && live.stats.steps > 20"), `start-up ${what}: the simulation runs`);
        if (query.includes("relax=1")) check(bar && (await st.js("live.stats.startLabel")).includes("relaxed in your browser"), `start-up ${what}: shows a progress bar, then says it relaxed here, and that it is not his layout`);
        else {
          check(!bar && (await st.js("live.stats.startLabel")).includes("his placement exactly") && (await st.js("live.stats.startLabel")).includes("not relaxed"), `start-up ${what}: no relaxation, no progress bar, and the page says it starts from his placement`);
          await Bun.sleep(2500);
          const rms = await st.js("live.stats.placementRms"), deg = await st.js("live.stats.placementDeg");
          check(rms < 0.5 && deg < 30, `${what}: the state stays at his layout (rms ${rms.toFixed(2)} fm, mean turn ${deg.toFixed(0)}°)`);
        }
        check(long.every((x: number[]) => x[1] <= 50), `start-up ${what}: no long task over 50 ms on the main thread (${long.length ? long.map((x: number[]) => x[1] + " ms").join(", ") : "none"})`);
        check(st.errors.length === 0, `start-up ${what}: no errors ${st.errors.join(" | ")}`);
        await st.close();
      }
      // the offline relax cache is superseded (RELAX_VERSION): nothing is served
      check((await fetch(BASE + "live/relaxed/nuc-2-1.json")).status === 404, "the superseded relax cache is not served");
      // SPEC draft 2: his placement is the scene. 4He moves in his own three ansatz modes, 12C stands still, free dynamics is an opt-in
      {
        const st = await gbrowser.openTab();
        await st.send("Page.navigate", { url: BASE + "live/4He?noise=0&kstr=3" });
        await st.until("window.live?.ready && live.stats.steps > 20", "4He in his ansatz modes");
        check(await st.js("live.stats.model === 'ansatz' && live.stats.engine === 'analytic'"), "4He starts in his ansatz modes (analytic: nothing is integrated)");
        check((await st.js("live.stats.startLabel")).includes("his three ansatz modes"), "the page says it moves in his three ansatz modes");
        await Bun.sleep(600);
        check(await st.js("live.stats.v < 1e-6"), "at zero noise the modes are at rest");
        await st.js("live.kick(-1)");
        await Bun.sleep(900);
        const e1 = await st.js("live.stats.v"), rms = await st.js("live.stats.placementRms");
        check(e1 > 1e-4 && rms > 0.002 && rms < 0.5, `a kick puts energy into the modes (${e1.toExponential(1)} MeV) and the state moves a little from his layout (rms ${rms.toFixed(3)} fm, drawn ×20)`);
        await st.js("document.querySelector('#noise').value = 1");
        await Bun.sleep(900);
        check(await st.js("live.stats.placementRms") < 0.5 && await st.js("live.stats.placementDeg") < 60, "at the highest noise it still stays at his layout");
        check(st.errors.length === 0, `no errors with his ansatz modes ${st.errors.join(" | ")}`);
        await st.close();
        const sa = await gbrowser.openTab();
        await sa.send("Page.navigate", { url: BASE + "live/12C?noise=1" });
        await sa.until("window.live?.ready && live.stats.steps > 20", "12C static");
        await Bun.sleep(1500);
        check(await sa.js("live.stats.model === 'static'") && (await sa.js("live.stats.startLabel")).includes("nothing moves") && await sa.js("live.stats.placementRms") < 1e-3, "12C has no ansatz modes: it stands still at his placement and says so");
        await sa.js("live.kick(-1)"); await Bun.sleep(400);
        check(await sa.js("(live.stats.kicks || 0) === 0 && live.stats.placementRms < 1e-3"), "a kick does nothing in the static scene");
        await sa.close();
        const fr = await gbrowser.openTab();
        await fr.send("Page.navigate", { url: BASE + "live/4He?model=free" });
        await fr.until("window.live?.ready && live.stats.steps > 20", "free dynamics");
        check(await fr.js("live.stats.model === 'spec'") && (await fr.js("live.stats.startLabel")).includes("relaxes away from his layout"), "free dynamics is available as an opt-in and says that it relaxes away from his layout");
        check(await fr.js("MODELS.spec.pauli === 0"), "the Pauli stand-in is off");
        await fr.close();
      }
      // the shared renderer and its governor: one draw call, a ladder from at most 120 Hz down to a steady 12 fps, the colour switch
      check(await gt.js("live.gfx().stats.draws === 1"), "/live draws the whole nucleus in one call (the shared renderer)");
      check(await gt.js("(() => { const r = live.loop().rungs(); return r[0].fps <= 120 && r[r.length - 1].fps === 12; })()"), "/live's governor ladder starts at no more than 120 Hz and ends at a steady 12 fps");
      await gt.js("document.querySelector('#colour').value = 'kind'; document.querySelector('#colour').dispatchEvent(new Event('change'))");
      check(await gt.js("live.gfx().colourMode === 'kind'"), "/live has the copper / silver switch");
      await gt.js("live.kick(0)");
      await gt.until("live.stats.kicks >= 1", "a kick on the GPU");
      await Bun.sleep(800);
      await gt.shot(join(SHOTS, "check-live-gpu.png"));
    }
    check(gt.errors.length === 0, `no errors on /live (GPU) ${gt.errors.join(" | ")}`);
  } finally { await gbrowser.close(); }

}

if (import.meta.main) {
  const BASE = process.argv[2] ?? "http://127.0.0.1:8793/", SHOTS = process.argv[3] ?? join(import.meta.dir, "snapshots");
  mkdirSync(SHOTS, { recursive: true });
  const browser = await launch(["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--window-size=1600,900", "--force-gpu-mem-available-mb=2048"]);
  let failures = 0;
  const check = (ok: boolean, what: string) => { console.log(`${ok ? "ok  " : "FAIL"} ${what}`); if (!ok) failures++; };
  const openTab = async () => { const t = await browser.openTab(); return { ...t, shot: (name: string) => t.shot(join(SHOTS, name)) }; };
  try { await liveChecks({ BASE, SHOTS, check, openTab }); } finally { await browser.close(); }
  console.log(failures ? `${failures} FAILED` : "all passed");
  process.exit(failures ? 1 : 0);
}
