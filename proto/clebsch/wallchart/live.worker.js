// The /live physics, off the main thread (page: live.ts; drawing and input: live.client.js; the step itself: live.sim.js).
// The worker owns the engine (WebGPU compute, or the JS twin), the relaxation of a placement that has no cached
// relaxed state, and the pacing of the simulation. The page only renders the latest state it was sent and handles
// input, so it never waits for physics. OURS.
//
//   page -> worker   init {nuc, version, qs, ctrl, manual}   ctrl {c}   kick {knot}   reset   setModel {id}
//                    setReplicas {R}   advance {dtw, seq}  (manual mode: record-live.ts)   selfTest {n, temp, id}
//   worker -> page   ready {...}  model {...}  progress {phase, frac, text}  relaxed {label, ...}
//                    state {view, obs, simTime, steps, realtime}  selfTest {...}  error {message}
"use strict";
importScripts("/live.sim.js");

let nuc = null, sys = null, engine = null, P = null, modelId = "spec", version = "", opts = {}, manual = false;
let ctrl = { noise: 0.35, damp: 0.6, gear: 6, kstr: 1, speed: 1, playing: true, tether: false, exag: 20 };
let ansatzData = null, gpuOK = false;
let relax = null, simTime = 0, steps = 0, acc = 0, kickCount = 0, pendingKick = null, fallbackReason = "";
let wanted = 0, done = 0, realtime = 1, windowAt = 0, msPerStep = 0.5, lastPost = 0, lastReads = -1, lastProgress = 0, generation = 0;
const post = (m, transfer) => postMessage(m, transfer);

async function makeEngine(s, R) {
  if (opts.cpu !== "1") {
    try { return await GpuEngine.create(s, R); } catch (e) { fallbackReason = String(e.message ?? e); }
  } else fallbackReason = "?cpu=1";
  return new CpuEngine(s, Math.min(R, 8));
}

/** controls -> model quantities; the same mapping the page shows next to its sliders */
function applyCtrl() {
  const m = sys.model, s = ctrl.noise, d = ctrl.damp;
  P.temp = m.temp(s); P.gV = P.gW = m.gamma(d);
  P.mu = m.gear(ctrl.gear) * Math.min(1, 4 / Math.max(4, sys.nC)); // placeholder, dense nuclei: keep the explicit step stable
  P.gGear = m.kind === "spec" ? m.gear(ctrl.gear) : 0;
  P.kickV = m.kickV * ctrl.kstr; P.kickW = m.kickW * ctrl.kstr; P.spinOn = 1;
  // the tether (SPEC 3.7) was withdrawn in draft 2: only a debug flag (?tether=1) can turn it on
  P.tetX = m.kind === "spec" && ctrl.tether ? m.tetX : 0; P.tetR = m.kind === "spec" && ctrl.tether ? m.tetR : 0;
  P.exag = ctrl.exag;
}

/** the state of a relaxed placement: knots at rest, the spin at the synchronous value (L = S e3) */
function initFrom(c, q) {
  const init = new Float32Array(sys.A * SW * 4);
  for (let i = 0; i < sys.A; i++) {
    const g = i * SW * 4, [w, x, y, z] = [q[4 * i], q[4 * i + 1], q[4 * i + 2], q[4 * i + 3]];
    const S = KCONST.per[sys.consts[4 * (CB + 4 * i + 3) + 2]].S;
    init.set([c[3 * i], c[3 * i + 1], c[3 * i + 2]], g); init.set([w, x, y, z], g + 4);
    init.set([S * 2 * (x * z + w * y), S * 2 * (y * z - w * x), S * (1 - 2 * (x * x + y * y))], g + 16);
  }
  return init;
}

function info(extra = {}) {
  return { type: "model", id: modelId, A: sys.A, nC: sys.nC, omegaS: sys.omegaS, pairs: sys.pairs, R: sys.R, engine: engine.kind, reason: fallbackReason, replicas: engine.R, ...extra };
}
function sendState() {
  const view = engine.view.slice(), obs = engine.obs.slice();
  post({ type: "state", view, obs, simTime, steps, realtime }, [view.buffer, obs.buffer]);
  lastPost = performance.now();
}

async function setModel(id) {
  const my = ++generation;
  modelId = id; const m = MODELS[id];
  sys = buildSystem(nuc, m); P = makeParams(m); applyCtrl();
  const R = engine.R;
  if (m.kind === "static" || m.kind === "ansatz") {
    // his placement, analytically: nothing is integrated. The ansatz modes (his own, SPEC section 10) exist for 4He only
    engine.dispose?.(); engine = new AnsatzEngine(sys, R, m.kind === "ansatz" ? ansatzData : null);
  } else if (gpuOK && opts.cpu !== "1") {
    if (engine.kind === "WebGPU") engine.setup(R, sys); else { engine.dispose?.(); try { engine = await GpuEngine.create(sys, R); } catch (e) { engine = new CpuEngine(sys, Math.min(R, 8)); } }
  } else { engine.dispose?.(); engine = new CpuEngine(sys, Math.min(R, 8)); }
  acc = 0; simTime = 0; pendingKick = null; relax = null;
  post(info({ placement: "the paper's placement or the zoo's shape, not relaxed" }));
  sendState();
  sys.placement = sys.init.slice();                       // his placement (or the zoo's shape), exactly: what every start is
  const his = nuc.source === "paper" ? `his placement exactly (${nuc.note.replace(/\s+/g, " ")})` : "the zoo search's shape (OURS), not his placement";
  startLabel = `start: ${his}, not relaxed` + (m.kind === "static" ? "; nothing moves in this mode: no ansatz modes for this nucleus yet (SPEC draft 2 §10: only ⁴He so far), the synchronous spin is drawn" :
    m.kind === "ansatz" ? "; moving in his own three ansatz modes (his V), the synchronous spin drawn" :
    m.kind === "spec" ? "; free dynamics on his V without his constraints: it relaxes away from his layout" + (P.tetX > 0 ? "; DEBUG: the withdrawn OURS tether is on" : "") + (m.pauli > 0 ? "; DEBUG: the OURS Pauli stand-in is on" : "") : "; artistic stand-in dynamics, not his physics");
  post({ type: "relaxed", source: "placement", label: startLabel });
  if (opts.relax === "1" && m.kind === "spec") beginRelax(my);
}

/** Opt-in: the nearest minimum of V under OURS draft model. It is NOT his layout (static V favours compact clumps, M02 l.15-19). */
async function beginRelax(my = generation) {
  if (!sys || sys.model.kind !== "spec" || relax) return;
  const m = sys.model, card = `nuc-${nuc.Z}-${nuc.N}`;
  try {   // a relaxed placement from the offline cache, if one made under the current version exists (superseded entries are not served)
    if (opts.cache === "0") throw new Error("?cache=0");
    const r = await fetch(`/live/relaxed/${card}.json`);
    if (my !== generation) return;
    if (r.ok) {
      const rec = await r.json();
      if (rec.kinds === nuc.trefoils.map((t) => (t.kind === "p" ? "p" : "n")).join("") && rec.c.length === 3 * sys.A) {
        engine.reset(initFrom(rec.c, rec.q)); engine.setLayout(rec.c, rec.q); simTime = 0; sendState();
        post({ type: "relaxed", source: "cache", version: rec.version, V: rec.V_quench,
          label: `relaxed by us under OURS draft model (${rec.version}, V = ${rec.V_quench.toFixed(1)} MeV from ${rec.V_placement.toFixed(1)} MeV): NOT his layout` });
        return;
      }
    }
  } catch (e) { /* none: relax here */ }
  if (my !== generation) return;
  relax = { left: Math.round(m.relaxTime / m.h), total: Math.round(m.relaxTime / m.h), t0: performance.now(), V0: 0 };
  post({ type: "progress", phase: "relax", frac: 0, text: "relaxing under OURS draft model (not his layout)" });
}
/** back to his placement, exactly */
function endRelax() {
  relax = null;
  const A = sys.A, c = new Float32Array(3 * A), q = new Float32Array(4 * A);
  for (let i = 0; i < A; i++) { c.set(sys.placement.subarray(SW * 4 * i, SW * 4 * i + 3), 3 * i); q.set(sys.placement.subarray(SW * 4 * i + 4, SW * 4 * i + 8), 4 * i); }
  engine.reset(sys.placement.slice()); engine.setLayout(c, q); simTime = 0; sendState();
  post({ type: "progress", phase: "relax", frac: 1, text: "" });
  post({ type: "relaxed", source: "placement", label: startLabel });
}
let startLabel = "";

/** damped dynamics with the spin off, as dyn.py quench() does, in chunks; then the state becomes the reset state */
function relaxChunk() {
  const m = sys.model, p = { ...P, temp: 0, gV: m.relaxGamma, gW: m.relaxGamma, gGear: 0, spinOn: 0, tetX: 0, tetR: 0 };
  const n = Math.min(relax.left, engine.kind === "CPU" ? 30 : 60);
  if (n > 0) {
    if (engine.advance(n, p, null) > 0) relax.left -= n;
    if (performance.now() - lastProgress > 120) { lastProgress = performance.now(); post({ type: "progress", phase: "relax", frac: 1 - relax.left / relax.total, text: "relaxing in the worker" }); }
  } else if (!engine.busy) {
    const v = engine.view, A = sys.A, c = new Float32Array(3 * A), q = new Float32Array(4 * A);
    for (let i = 0; i < A; i++) { c.set(v.subarray(SW * 4 * i, SW * 4 * i + 3), 3 * i); q.set(v.subarray(SW * 4 * i + 4, SW * 4 * i + 8), 4 * i); }
    const secs = (performance.now() - relax.t0) / 1000;
    relax = null;
    engine.reset(initFrom(c, q)); engine.setLayout(c, q); simTime = 0; sendState();
    post({ type: "progress", phase: "relax", frac: 1, text: "" });
    post({ type: "relaxed", source: "worker", label: `relaxed in your browser under OURS draft model (a worker, ${secs.toFixed(1)} s): NOT his layout, the tether now holds this one` });
  }
}

function tick(dtw) {
  applyCtrl();
  if (relax) { relaxChunk(); return; }
  const m = sys.model;
  if (!(ctrl.playing || pendingKick)) return;
  acc += dtw * ctrl.speed * m.sps; wanted += dtw * ctrl.speed * m.sps;
  let n = Math.floor(acc);
  // the CPU step blocks the worker: keep one turn near 10 ms so that messages (kicks, sliders) are answered promptly
  n = Math.min(n, engine.kind === "CPU" ? Math.max(1, Math.floor(10 / msPerStep)) : 30);
  if (pendingKick && n < 1) n = 1;
  acc -= Math.floor(acc);
  if (n < 1) return;
  const t0 = performance.now();
  const did = engine.advance(n, P, pendingKick);
  if (did > 0) {
    pendingKick = null; simTime += did * P.dt; steps += did; done += did;
    if (engine.kind === "CPU") msPerStep = 0.8 * msPerStep + 0.2 * Math.max(0.01, (performance.now() - t0) / did);
  }
}

async function loop() {
  let last = performance.now();
  for (;;) {
    await new Promise((r) => setTimeout(r, relax ? 0 : 3));
    if (!engine) { last = performance.now(); continue; }
    const now = performance.now(), dtw = Math.min((now - last) / 1000, 0.1);
    last = now;
    try {
      if (manual && !relax) continue; // record-live.ts steps it
      tick(dtw);
      if (now - windowAt > 600) { realtime = wanted > 1 ? Math.min(1.2, done / wanted) : 1; wanted = done = 0; windowAt = now; }
      const fresh = engine.kind !== "WebGPU" ? now - lastPost > 14 && !relax : engine.reads !== lastReads && now - lastPost > 10 && !relax;
      if (fresh) { lastReads = engine.reads; sendState(); }
    } catch (e) { post({ type: "error", message: String(e.stack ?? e) }); }
  }
}

// compare the two engines on the same start: the largest difference over the first replicas after n steps
async function selfTest(n = 200, temp = 0.3, id = modelId) {
  const model = MODELS[id], s = buildSystem(nuc, model), p = { ...makeParams(model), temp, gGear: model.kind === "spec" ? 5 : 0, gV: model.kind === "spec" ? 0.02 : 0.6, nA: s.A, nK: s.nK };
  p.mu = 6;
  // the placement has 90-degree pairs, where the spin-axis term jumps with the sign of e3_i.e3_j: start from a jittered copy,
  // so that float rounding does not decide a branch
  for (let i = 0; i < s.A; i++) {
    const g = SW * 4 * i, v = [gauss(5, i * 8, 1), gauss(5, i * 8 + 1, 1), gauss(5, i * 8 + 2, 1)].map((x) => x * 0.12), a = Math.hypot(...v), h = 0.5 * a, k = a > 0 ? Math.sin(h) / a : 0;
    for (let c = 0; c < 3; c++) s.init[g + c] += 0.05 * gauss(6, i * 8 + c, 1);
    const q = [s.init[g + 4], s.init[g + 5], s.init[g + 6], s.init[g + 7]], r = [Math.cos(h), v[0] * k, v[1] * k, v[2] * k], o = [0, 0, 0, 0];
    qmulJ(r, q, o);
    const nn = Math.hypot(...o); for (let c = 0; c < 4; c++) s.init[g + 4 + c] = o[c] / nn;
    const e = qrotJ(o.map((x) => x / nn), [0, 0, 1], [0, 0, 0]), S = s.consts[4 * (CB + 4 * i + 2) + 3];
    for (let c = 0; c < 3; c++) s.init[g + 16 + c] = S * e[c];
  }
  const out = { cpu: true, gpu: false, n, model: id, maxDiff: null, reason: fallbackReason };
  const a = new CpuEngine(s, 2);
  a.advance(n, { ...p }, { knot: 0, id: 1 });
  let g = null;
  try { g = await GpuEngine.create(s, 2); } catch (e) { out.reason = String(e.message ?? e); }
  if (g) {
    for (let d = 0; d < n;) {
      const k = Math.min(50, n - d);
      g.advance(k, { ...p }, d === 0 ? { knot: 0, id: 1 } : null); d += k;
      while (g.busy) await new Promise((r) => setTimeout(r, 2));
    }
    out.gpu = true; let d = 0, scale = 0;
    for (let i = 0; i < a.view.length; i++) { d = Math.max(d, Math.abs(a.view[i] - g.view[i])); scale = Math.max(scale, Math.abs(a.view[i])); }
    out.maxDiff = d; out.scale = scale; out.cpuC = a.obs[1]; out.gpuC = g.obs[1]; g.dispose();
  }
  return out;
}

onmessage = async (e) => {
  const m = e.data;
  try {
    switch (m.type) {
      case "init": {
        nuc = m.nuc; version = m.version; opts = m.qs; manual = !!m.manual; Object.assign(ctrl, m.ctrl);
        const first = buildSystem(nuc, MODELS.placeholder);
        engine = await makeEngine(first, +(opts.replicas || 1));
        gpuOK = engine.kind === "WebGPU";
        try { const r = await fetch(`/live/ansatz/nuc-${nuc.Z}-${nuc.N}.json`); if (r.ok) ansatzData = await r.json(); } catch (e) { /* none */ }
        if (opts.pauli === "1") MODELS.spec.pauli = 1;
        if (opts.tether === "1") ctrl.tether = true;
        const want = opts.model === "free" ? "spec" : opts.model;
        // his placement is the default for every nucleus: with his ansatz modes where there are any (4He), else static
        const id = MODELS[want] && !(want === "ansatz" && !ansatzData) ? want : ansatzData ? "ansatz" : "static";
        sys = first; P = makeParams(MODELS.placeholder);
        post({ type: "ready", engine: engine.kind, reason: fallbackReason, replicas: engine.R });
        await setModel(MODELS[id] ? id : "placeholder");
        loop();
        break;
      }
      case "ctrl": { const t = ctrl.tether; Object.assign(ctrl, m.c); if (opts.tether !== "1") ctrl.tether = t; break; }
      case "kick": if (!relax) { pendingKick = { knot: m.knot, id: ++kickCount }; ctrl.playing = true; } break;
      case "reset": if (relax) break; engine.reset(); simTime = 0; acc = 0; pendingKick = null; sendState(); break;
      case "relax": if (m.on) beginRelax(); else endRelax(); break;
      case "setModel": await setModel(m.id); break;
      case "setReplicas": {
        if (engine.kind === "analytic") { const k = sys.model.kind; engine = new AnsatzEngine(sys, m.R, k === "ansatz" ? ansatzData : null); }
        else if (engine.kind === "WebGPU") engine.setup(m.R, sys); else { engine.dispose(); engine = new CpuEngine(sys, Math.min(m.R, 8)); }
        simTime = 0; acc = 0; post(info()); sendState(); break;
      }
      case "advance": {
        // manual mode: one frame of the recording, then the answer
        applyCtrl();
        if (!relax) {
          while (engine.busy) await new Promise((r) => setTimeout(r, 1));
          acc += m.dtw * ctrl.speed * sys.model.sps;
          let n = Math.floor(acc); acc -= n;
          if (pendingKick && n < 1) n = 1;
          if (n > 0) { const did = engine.advance(n, P, pendingKick); if (did > 0) { pendingKick = null; simTime += did * P.dt; steps += did; } }
          while (engine.busy) await new Promise((r) => setTimeout(r, 1));
        }
        const view = engine.view.slice(), obs = engine.obs.slice();
        post({ type: "state", view, obs, simTime, steps, realtime, seq: m.seq }, [view.buffer, obs.buffer]);
        break;
      }
      case "selfTest": post({ type: "selfTest", id: m.id, result: await selfTest(m.n, m.temp, m.model) }); break;
    }
  } catch (err) { post({ type: "error", message: String(err.stack ?? err) }); }
};
