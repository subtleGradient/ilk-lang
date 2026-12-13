// In-browser checks, run with ?selftest against a real replay server. Output goes to <pre id="out"> (read by check.sh).
// expect.json (optional, written by check.py from the compact inputs alone) gives independent numbers per step.
export async function run(app, { open, seek, refreshRuns }) {
  if (new URLSearchParams(location.search).get("selftest") === "store") return storeRun(app, { open, seek, refreshRuns });
  const out = document.createElement("pre"); out.id = "out"; document.body.append(out);
  let fails = 0;
  const log = (s) => { out.textContent += s + "\n"; };
  const ok = (c, name, extra = "") => { if (!c) fails++; log(`${c ? "PASS" : "FAIL"} ${name} ${extra}`); };
  const near = (a, b, tol) => Math.abs(a - b) <= tol * Math.max(1, Math.abs(b));
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  try {
    const runs = (await refreshRuns()).map((r) => r.run);
    const find = (re) => runs.find((r) => re.test(r));
    const expect = await fetch("expect.json").then((r) => (r.ok ? r.json() : null)).catch(() => null);

    // ---- layout (this page is loaded at the viewport the harness chose)
    const wide = [...document.querySelectorAll("body *")].filter((n) => n.getBoundingClientRect().right > innerWidth + 1).slice(0, 6).map((n) => `${n.tagName.toLowerCase()}#${n.id}.${n.className}:${Math.round(n.getBoundingClientRect().right)}`);
    ok(document.documentElement.scrollWidth <= innerWidth + 1, "no horizontal overflow", `scrollWidth=${document.documentElement.scrollWidth} innerWidth=${innerWidth} ${wide.join(" ")}`);
    const cv = document.getElementById("gl"); ok(cv.clientWidth > 100 && cv.clientHeight > 100 && cv.clientWidth <= innerWidth, "canvas fits viewport", `${cv.clientWidth}x${cv.clientHeight}`);

    // ---- MEET: historical control regenerated from a checkpoint
    const meet = find(/^meet-.*-checkpoint-/);
    ok(!!meet, "meet checkpoint run listed", String(meet));
    await open(meet);
    ok(/Not physical evidence/.test(document.getElementById("banner").textContent), "control banner says not physical evidence");
    ok(app.end?.data.status === "ok", "meet run ended ok");
    ok(app.meta.custody?.klass === "control" && app.meta.custody.evidence === false && /Custody: control, pinned, evidence: no/.test(document.getElementById("banner").textContent), "viewer shows pinned control custody, evidence no", JSON.stringify(app.meta.custody?.recipe?.slice(0, 12)));
    const names = new Set(app.events.map((e) => e.name));
    ok(["opening", "resume", "verify", "input"].every((n) => names.has(n)), "meet events present", [...names].join(","));
    ok(app.samples.some((s) => s.origin.startsWith("regenerated")) && app.samples.some((s) => s.origin === "stored"), "stored and regenerated states both present");
    const S = app.samples;
    ok(S[0].step === -1 && app.meta.physical_time === true && app.meta.t_units === "t_r", "rest sample first; physical time in t_r");
    // actual state
    const k250 = S.findIndex((s) => s.step === 250);
    await seek(S[k250].t, false); await sleep(30);
    ok(app.lastDraw.kind === "actual" && /ACTUAL/.test(document.getElementById("badges").textContent), "stored time is labelled ACTUAL");
    // interpolated: two regenerated consecutive samples in the same epoch
    const k = S.findIndex((s, n) => n > k250 && S[n + 1] && s.ext && S[n + 1].ext && s.seam && S[n + 1].seam && s.seam.epoch === S[n + 1].seam.epoch);
    const mid = (S[k].t + S[k + 1].t) / 2; await seek(mid, false);
    ok(app.lastDraw.kind === "interpolated" && /INTERPOLATED/.test(document.getElementById("badges").textContent), "midpoint between stored states is labelled INTERPOLATED", `steps ${S[k].step}-${S[k + 1].step}`);
    const a = await app.run.mesh(S[k].seam), b = await app.run.mesh(S[k + 1].seam); const st = app.lastDraw;
    let worst = 0; for (let i = 0; i < a.verts.length; i++) worst = Math.max(worst, Math.abs(st.seamV[i] - (a.verts[i] + b.verts[i]) / 2));
    ok(worst < 1e-6, "interpolated corners equal the stored midpoint", `max diff ${worst.toExponential(2)}`);
    ok(/colors from step/.test(document.getElementById("badges").textContent) && /not interpolated/.test(document.getElementById("diag").textContent), "fields/diagnostics marked held, not interpolated");
    // held: the epoch change when the first seams appear
    const e = S.findIndex((s, n) => S[n + 1] && !s.seam && S[n + 1].seam);
    if (e >= 0) { await seek((S[e].t + S[e + 1].t) / 2, false); ok(app.lastDraw.kind === "held", "across a topology change the earlier state is HELD", `steps ${S[e].step}-${S[e + 1].step}`); }
    else log("NOTE no stored pair straddles a topology change in this run");
    // seams (shattered boundary): the opening must be present as actual geometry
    await seek(S.at(-1).t, false); const last = S.at(-1); ok(last.diag.values.missing_volume > 0 && last.diag.values.open_faces > 0, "final state has positive missing volume and open faces", `missing=${last.diag.values.missing_volume}`);
    // pixels drawn
    const gl = cv.getContext("webgl2"); const px = new Uint8Array(cv.width * cv.height * 4); gl.readPixels(0, 0, cv.width, cv.height, gl.RGBA, gl.UNSIGNED_BYTE, px);
    let lit = 0; for (let i = 0; i < px.length; i += 4) if (px[i] + px[i + 1] + px[i + 2] > 60) lit++;
    ok(lit > 200, "canvas has drawn pixels", `${lit} lit`);
    // pick: project a known element and tap it
    const dr = app.lastDraw; const idx = 7; const { MVP } = app.view;
    const p = dr.pos; const x = MVP[0] * p[idx * 3] + MVP[4] * p[idx * 3 + 1] + MVP[8] * p[idx * 3 + 2] + MVP[12], y = MVP[1] * p[idx * 3] + MVP[5] * p[idx * 3 + 1] + MVP[9] * p[idx * 3 + 2] + MVP[13], w = MVP[3] * p[idx * 3] + MVP[7] * p[idx * 3 + 1] + MVP[11] * p[idx * 3 + 2] + MVP[15];
    const hit = app.pickAt(((x / w) * 0.5 + 0.5) * app.view.w, (0.5 - (y / w) * 0.5) * app.view.h); await sleep(60);
    const panel = document.getElementById("pick").textContent;
    ok(hit != null && /stress_xx/.test(panel) && /q: not recorded|q: not recorded at this step/.test(panel) && /failed causality/.test(document.getElementById("pick").innerHTML), "pick shows tensor components, law label and missing PP channels", `element ${hit}`);
    // rest sample carries the PP channels it stored
    await seek(S[0].t, false); await sleep(30); app.pickAt(...[app.view.w / 2, app.view.h / 2]);
    app.picked = 0; await seek(S[0].t, false); await sleep(30);
    ok(/<td>q<\/td>/.test(document.getElementById("pick").innerHTML) && /<td>slip_x<\/td>/.test(document.getElementById("pick").innerHTML), "rest sample shows its stored PP channels (q, slip, rotation)", document.getElementById("pick").textContent.slice(0, 160));
    // independent numbers from the compact inputs
    if (expect?.meet) for (const [step, v] of Object.entries(expect.meet)) {
      const s = S.find((q) => q.step === +step); if (!s) { ok(false, `expected step ${step} present`); continue; }
      const d = s.diag.values; const pr = await app.run.particles(s.el); let sx = 0; for (let i = 0; i < pr.pos.length; i++) sx += pr.pos[i];
      ok(near(d.kinetic_energy, v.ke, 1e-12) && near(d.occupied_volume, v.vol, 1e-12) && near(sx, v.sum_pos, 1e-5), `step ${step} matches the compact input`, `KE ${d.kinetic_energy} vs ${v.ke}`);
    }

    // ---- manufactured octahedron: recontact and reopening
    const fc = find(/^faces-.*-checkpoint-/); ok(!!fc, "faces checkpoint run listed");
    await open(fc);
    const en = app.events.map((e) => e.name); ok(["release", "opening", "recontact", "reopening", "resume"].every((n) => en.includes(n)), "release, opening, recontact, reopening, resume all present", en.join(","));
    ok(app.meta.physical_time === false && /tick/.test(document.getElementById("clock").textContent + app.meta.t_units), "manufactured control carries no physical time");
    const mv = app.samples.map((s) => s.diag.values.missing_volume); ok(near(mv[0], 0, 1e-12) && near(mv[2], 2 / 3, 1e-12) && near(mv[3], 0, 1e-12) && near(mv[4], 2 / 3, 1e-12), "missing volume closed/open/closed/open", mv.map((x) => x.toFixed(3)).join(","));
    ok(app.samples.every((s) => !s.names.includes("stress_xx") && !s.names.includes("pressure")), "no stress channel invented for the prescribed control");
    await seek(app.samples[2].t, false); app.picked = 3; await seek(app.samples[2].t, false); await sleep(30);
    ok(/no constitutive law/.test(document.getElementById("pick").textContent), "pick states that no law was applied");

    // ---- unresolved stop
    const ls = find(/^faces-.*-lost-seams-/); ok(!!ls, "lost-seams run listed");
    await open(ls);
    ok(app.end.data.status === "unresolved" && app.end.data.last_valid_step === 3, "stop is recorded as unresolved with its last valid step");
    ok(/STOPPED UNRESOLVED/.test(document.getElementById("banner").textContent) && /STOPPED/.test(document.getElementById("badges").textContent), "unresolved stop is shown, no later state");
    ok(app.samples.at(-1).step === 3, "no state is shown after the last valid step", `last step ${app.samples.at(-1).step}`);

    // ---- regenerate on the server (small, cached mode) and a host-side job
    if (app.api) {
      const sel = document.getElementById("rArchive"); sel.value = [...sel.options].find((o) => /faces/.test(o.value))?.value ?? sel.value;
      document.getElementById("rMode").value = "recipe"; document.getElementById("rGo").click();
      for (let i = 0; i < 700 && !/faces-.*-recipe-/.test(app.runId ?? ""); i++) await sleep(250);
      ok(/faces-.*-recipe-/.test(app.runId ?? ""), "regenerate from recipe opened the new run", String(app.runId));
      const ver = app.events.filter((e) => e.name === "verify"); ok(ver.length === 5 && ver.every((e) => e.data.exact_match), "regenerated states match the stored compact input exactly", `${ver.length} checks`);
    }
  } catch (e) { fails++; log(`ERROR ${e.stack ?? e}`); }
  document.title = fails ? `FAIL ${fails}` : "ALL PASS"; log(`RESULT ${document.title}`);
}

// Store path: the server's archive holds a key resolved from a STORE3 store; regenerate it and compare identity.
async function storeRun(app, { open, seek, refreshRuns }) {
  const out = document.createElement("pre"); out.id = "out"; document.body.append(out);
  let fails = 0; const log = (s) => { out.textContent += s + "\n"; };
  const ok = (c, name, extra = "") => { if (!c) fails++; log(`${c ? "PASS" : "FAIL"} ${name} ${extra}`); };
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  try {
    const ex = (await fetch("expect.json").then((r) => r.json())).store;
    const a = await fetch("api/archive").then((r) => r.json());
    const row = a.archive.find((x) => x.name === ex.archive);
    ok(row && row.readable && row.recipe === ex.recipe, "store-resolved archive is listed with the store's recipe hash", row?.recipe?.slice(0, 12));
    ok(JSON.stringify(row?.steps) === JSON.stringify(ex.steps), "its stored steps equal the original run's", `${row?.steps?.length} steps`);
    const sel = document.getElementById("rArchive"); sel.value = ex.archive;
    document.getElementById("rMode").value = "checkpoint"; document.getElementById("rGo").click();
    for (let i = 0; i < 4000 && !(/-checkpoint-/.test(app.runId ?? "") && app.end && app.samples.length); i++) await sleep(50);
    ok(/^meet-.*-checkpoint-/.test(app.runId ?? ""), "viewer regenerated and opened the run", String(app.runId));
    const inp = app.events.find((e) => e.name === "input")?.data;
    ok(app.meta.params.recipe === ex.recipe && inp?.state_digest === ex.state, "opened run identity equals the store receipt (recipe and state digest)");
    const ver = app.events.filter((e) => e.name === "verify");
    ok(ver.length > 0 && ver.every((e) => e.data.exact_match), "regenerated states match the stored ones exactly", `${ver.length} checks`);
    ok(app.end?.data.status === "ok" && /Not physical evidence/.test(document.getElementById("banner").textContent), "run ended ok and carries the control banner");
    const stored = app.samples.filter((s) => s.origin === "stored").map((s) => s.step);
    const want = ex.steps.filter((s) => s <= 250); ok(JSON.stringify(stored) === JSON.stringify(want), "stored states shown (up to the step-250 checkpoint) are exactly the original run's steps", stored.join(","));
    const wide = [...document.querySelectorAll("body *")].filter((n) => n.getBoundingClientRect().right > innerWidth + 1).slice(0, 5).map((n) => `${n.tagName.toLowerCase()}#${n.id}:${Math.round(n.getBoundingClientRect().right)}`);
    ok(document.documentElement.scrollWidth <= innerWidth + 1, "no horizontal overflow", `${innerWidth}px sw=${document.documentElement.scrollWidth} ${wide.join(" ")} ${[...document.querySelectorAll("body *")].filter((n) => n.scrollWidth > n.clientWidth + 1 && n.clientWidth > 0).slice(0, 4).map((n) => `${n.tagName.toLowerCase()}#${n.id}.${n.className}:${n.scrollWidth}>${n.clientWidth}`).join(" ")}`);
  } catch (e) { fails++; log(`ERROR ${e.stack ?? e}`); }
  document.title = fails ? `FAIL ${fails}` : "ALL PASS"; log(`RESULT ${document.title}`);
}
