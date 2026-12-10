// Tripwire v0, the browser/worker port of the state checks in tripwire.py. FROZEN with tripwire-v0.toml. UNRATIFIED.
//
//   const tw = Tripwire.create(data);            // data = JSON of catalogue-v0.states.json (dev items only)
//   tw.check("4He", state)                       // -> [{item, ok, value, deviation, source}], stops at the first fail
//   const path = tw.path("live-relax/4He", "4He", { model: "spec-d1", onTrip: (receipt) => post(receipt) });
//   path.check(state, step)                      // -> null, or the receipt (and the path stays tripped)
//
// state = { kinds: ["p","p","n","n"], C: [[x,y,z],...], F: [[[e1x,e2x,e3x],[e1y,..],[e1z,..]],...] (rows of the
// 3x3 frame whose columns are e1 e2 e3, as assemblies.json), blocks?: ["a0",...] }. `F` may instead be given as
// quaternions `Q: [[w,x,y,z],...]`.
// The same items, order and tolerances as tripwire.py check_state; Python is the reference (selftest compares).
// No dependencies. Works in a Web Worker, a page or bun.
(function (root) {
  "use strict";
  const ORDER = { "pred:proper-frames": 0, placement: 1, "pred:4He-spin-nulls": 2, "pred:4He-angles": 3,
    static_v: 4, "pred:rigid-blocks": 5, "pred:no-crossing": 6, "pred:no-linking": 7 };

  function quatToMat(q) {
    const n = Math.hypot(q[0], q[1], q[2], q[3]); const w = q[0] / n, x = q[1] / n, y = q[2] / n, z = q[3] / n;
    return [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
      [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
      [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]];
  }
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const norm = (a) => Math.sqrt(dot(a, a));
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const mv = (F, v) => [F[0][0] * v[0] + F[0][1] * v[1] + F[0][2] * v[2], F[1][0] * v[0] + F[1][1] * v[1] + F[1][2] * v[2],
    F[2][0] * v[0] + F[2][1] * v[1] + F[2][2] * v[2]];
  const col = (F, k) => [F[0][k], F[1][k], F[2][k]];
  const det = (F) => F[0][0] * (F[1][1] * F[2][2] - F[1][2] * F[2][1]) - F[0][1] * (F[1][0] * F[2][2] - F[1][2] * F[2][0]) +
    F[0][2] * (F[1][0] * F[2][1] - F[1][1] * F[2][0]);

  function asState(s) {
    const F = s.F || s.Q.map(quatToMat);
    return { kinds: s.kinds.slice(), C: s.C.map((c) => c.slice()), F, blocks: s.blocks || s.kinds.map(() => ""),
      names: s.names || s.kinds.map((_, i) => String(i)) };
  }

  function relTurnDeg(Fi, Fj, Gi, Gj) {   // angle between Fi^T Fj and Gi^T Gj; ||Ra - Rb||_F = 2 sqrt2 sin(theta/2)
    let f2 = 0;
    for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) {
      let r1 = 0, r2 = 0;
      for (let k = 0; k < 3; k++) { r1 += Fi[k][a] * Fj[k][b]; r2 += Gi[k][a] * Gj[k][b]; }
      f2 += (r1 - r2) * (r1 - r2);
    }
    return 2 * Math.asin(Math.min(1, Math.sqrt(f2) / (2 * Math.SQRT2))) * 180 / Math.PI;
  }

  function create(data) {
    const T = data.templates, K = data.his_constants;
    const items = data.items;
    const rtMax = Math.max(T.p.rt, T.n.rt);
    const cut = 2 * data.rmax + 2 * rtMax + 1e-6;

    function stations(st) {   // [A][tau][s] -> xyz
      return st.kinds.map((k, i) => T[k].LOC.map((row) => row.map((r) => { const v = mv(st.F[i], r);
        return [st.C[i][0] + v[0], st.C[i][1] + v[1], st.C[i][2] + v[2]]; })));
    }
    function tangents(st) {
      return st.kinds.map((k, i) => T[k].TAN.map((row) => row.map((t) => mv(st.F[i], t))));
    }
    function nearPairs(st) {
      const out = [];
      for (let i = 0; i < st.C.length; i++) for (let j = i + 1; j < st.C.length; j++)
        if (norm(sub(st.C[i], st.C[j])) < cut) out.push([i, j]);
      return out;
    }
    function minContact(st) {
      const X = stations(st); let best = Infinity, where = null;
      for (const [i, j] of nearPairs(st)) {
        const rs = T[st.kinds[i]].rt + T[st.kinds[j]].rt;
        for (let t = 0; t < X[i].length; t++) for (const a of X[i][t]) for (const b of X[j][t]) {
          const r = norm(sub(a, b)) / rs;
          if (r < best) { best = r; where = [i, j]; }
        }
      }
      return [best === Infinity ? null : best, where];
    }
    function linking(st) {
      const P = st.kinds.map((k, q) => T[k].curve.map((c) => { const v = mv(st.F[q], c);
        return [st.C[q][0] + v[0], st.C[q][1] + v[1], st.C[q][2] + v[2]]; }));
      let best = 0, where = null;
      for (const [a, b] of nearPairs(st)) {
        const x = P[a], y = P[b], n = x.length; let lk = 0;
        for (let i = 0; i < n; i++) {
          const dx = sub(x[(i + 1) % n], x[i]); const mx = [x[i][0] + dx[0] / 2, x[i][1] + dx[1] / 2, x[i][2] + dx[2] / 2];
          for (let j = 0; j < y.length; j++) {
            const dy = sub(y[(j + 1) % y.length], y[j]); const my = [y[j][0] + dy[0] / 2, y[j][1] + dy[1] / 2, y[j][2] + dy[2] / 2];
            const r = sub(mx, my); const rn = norm(r);
            lk += dot(r, cross(dx, dy)) / (rn * rn * rn);
          }
        }
        lk /= 4 * Math.PI;
        if (Math.abs(lk) > Math.abs(best)) { best = lk; where = [a, b]; }
      }
      return [Math.abs(best), where];
    }
    // His static V (M02 eval_assembly l.258-306) on a fixed placement: all pairs, 3 synchronous phases.
    function vM02(st) {
      const X = stations(st), Tn = tangents(st), A = st.C.length;
      const RE2 = K.R_E * K.R_E; let V = 0;
      for (let i = 0; i < A; i++) for (let j = i + 1; j < A; j++) {
        const ki = st.kinds[i], kj = st.kinds[j];
        const sig2 = T[ki].rt * T[ki].rt + T[kj].rt * T[kj].rt;
        const fac = T[ki].ds * T[kj].ds / (4 * Math.PI * K.N_TAU);
        let s2 = 0, m1 = 0, b4 = 0;
        for (let t = 0; t < X[i].length; t++) for (let a = 0; a < X[i][t].length; a++) for (let b = 0; b < X[j][t].length; b++) {
          const df = sub(X[i][t][a], X[j][t][b]); const u = dot(df, df) + sig2; const d = Math.sqrt(u);
          const g = RE2 / (u + RE2);
          s2 += g * Math.exp(-d / K.R_2PI) / d;
          m1 += dot(Tn[i][t][a], Tn[j][t][b]) * g * Math.exp(-d / K.R_PI) / d;
          b4 += 1 / (u * u);
        }
        const s = dot(col(st.F[i], 2), col(st.F[j], 2));
        let v = ((-K.G_S + K.C_FB * Math.max(0, -s)) * s2 - K.G_M * m1 + K.G_B * b4) * fac;
        if (ki === "p" && kj === "p") { const dc = norm(sub(st.C[i], st.C[j])); v += K.ALPHA * K.HBAR_C / Math.sqrt(dc * dc + K.R2_EP); }
        V += v;
      }
      return V;
    }
    function kabsch(P, Q) {   // proper R minimising |R p - q|, via the quaternion method (Horn)
      const S = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
      for (let n = 0; n < P.length; n++) for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) S[a][b] += P[n][a] * Q[n][b];
      const N = [[S[0][0] + S[1][1] + S[2][2], S[1][2] - S[2][1], S[2][0] - S[0][2], S[0][1] - S[1][0]],
        [S[1][2] - S[2][1], S[0][0] - S[1][1] - S[2][2], S[0][1] + S[1][0], S[2][0] + S[0][2]],
        [S[2][0] - S[0][2], S[0][1] + S[1][0], -S[0][0] + S[1][1] - S[2][2], S[1][2] + S[2][1]],
        [S[0][1] - S[1][0], S[2][0] + S[0][2], S[1][2] + S[2][1], -S[0][0] - S[1][1] + S[2][2]]];
      let q = [1, 0.1, 0.2, 0.3];   // power iteration on N + c I for the top eigenvector
      const c = 1 + N.reduce((m, r) => m + r.reduce((s, v) => s + Math.abs(v), 0), 0);
      for (let it = 0; it < 200; it++) {
        const r = N.map((row, a) => row.reduce((s, v, b) => s + v * q[b], 0) + c * q[a]);
        const n = Math.hypot(...r); q = r.map((v) => v / n);
      }
      return quatToMat(q);
    }
    function correspond(st, ref) {
      const A = ref.kinds.length;
      if (st.kinds.join() === ref.kinds.join()) return [...Array(A).keys()];
      if ([...st.kinds].sort().join() !== [...ref.kinds].sort().join()) return null;
      const cm = (C) => { const m = [0, 0, 0]; C.forEach((c) => { m[0] += c[0] / C.length; m[1] += c[1] / C.length; m[2] += c[2] / C.length; }); return C.map((c) => sub(c, m)); };
      const Ps = cm(st.C), Qr = cm(ref.C);
      let perm = null, R = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
      for (let it = 0; it < 6; it++) {   // greedy assignment per kind, then refit (ICP); exact matches are found at once
        const Y = Ps.map((p) => mv(R, p)); const used = new Set(); perm = new Array(A);
        const cand = [];
        for (let a = 0; a < A; a++) for (let b = 0; b < A; b++) if (ref.kinds[a] === st.kinds[b]) cand.push([norm(sub(Qr[a], Y[b])), a, b]);
        cand.sort((x, y) => x[0] - y[0]); const done = new Set();
        for (const [, a, b] of cand) if (!done.has(a) && !used.has(b)) { perm[a] = b; done.add(a); used.add(b); }
        R = kabsch(perm.map((b) => Ps[b]), Qr);
      }
      return perm;
    }
    function placementDeviation(st, ref) {
      const perm = correspond(st, ref);
      if (!perm) return { max_dd: Infinity, max_turn: Infinity };
      let mdd = 0, mt = 0, wdd = null, wt = null;
      for (let i = 0; i < perm.length; i++) for (let j = i + 1; j < perm.length; j++) {
        const pi = perm[i], pj = perm[j];
        const dd = Math.abs(norm(sub(st.C[pi], st.C[pj])) - norm(sub(ref.C[i], ref.C[j])));
        const tn = relTurnDeg(st.F[pi], st.F[pj], ref.F[i], ref.F[j]);
        if (dd > mdd) { mdd = dd; wdd = ref.names[i] + "-" + ref.names[j]; }
        if (tn > mt) { mt = tn; wt = ref.names[i] + "-" + ref.names[j]; }
      }
      return { max_dd: mdd, max_turn: mt, where_dd: wdd, where_turn: wt };
    }
    function spins4He(st) {
      const e3 = st.F.map((F) => col(F, 2)); const s = [0, 0, 0]; e3.forEach((e) => { s[0] += e[0]; s[1] += e[1]; s[2] += e[2]; });
      let err = 0;
      for (let a = 0; a < 4; a++) for (let b = a + 1; b < 4; b++) {
        const want = st.kinds[a] === st.kinds[b] ? -1 : 0; err = Math.max(err, Math.abs(dot(e3[a], e3[b]) - want));
      }
      return [norm(s), err];
    }
    const blockTmpl = {};
    for (const it of items) if (it.kind === "placement" && it.gated && ({ "2H": 1, "3H": 1, "3He": 1, "4He": 1 })[it.nuclide])
      blockTmpl[{ "2H": "d", "3H": "3H", "3He": "3He", "4He": "4He" }[it.nuclide]] = asState(it.state);

    function stateItems(nuclide) {
      const out = items.filter((it) =>
        (it.kind === "predicate" && it.gated !== false && (it.scope === "every state" || it.scope === "states that declare blocks" ||
          (it.scope === "4He star" && nuclide === "4He"))) ||
        (it.kind === "placement" && it.nuclide === nuclide && it.gated) ||
        (it.kind === "static_v" && it.nuclide === nuclide && it.default));
      return out.sort((a, b) => (ORDER[a.id] ?? ORDER[a.kind] ?? 9) - (ORDER[b.id] ?? ORDER[b.kind] ?? 9));
    }

    function evalItem(it, st) {
      if (it.id === "pred:proper-frames") { const v = Math.min(...st.F.map(det)); return [v >= it.value - it.tolerance, v]; }
      if (it.id === "pred:no-crossing") { const [v, w] = minContact(st); return [v === null || v >= it.value - it.tolerance, v, { pair: w }]; }
      if (it.id === "pred:no-linking") { const [v, w] = linking(st); return [v <= it.value + it.tolerance, v, { pair: w }]; }
      if (it.id === "pred:4He-spin-nulls") { const [v] = spins4He(st); return [v <= it.tolerance, v]; }
      if (it.id === "pred:4He-angles") { const [, v] = spins4He(st); return [v <= it.tolerance, v]; }
      if (it.id === "pred:rigid-blocks") {
        const groups = {}; st.blocks.forEach((b, q) => { if (b) (groups[b] = groups[b] || []).push(q); });
        let w = { max_dd: 0, max_turn: 0 }, wb = null;
        for (const [b, idx] of Object.entries(groups)) {
          const k = idx.map((q) => st.kinds[q]).sort().join("");
          const bk = { np: "d", nnp: "3H", npp: "3He", nnpp: "4He" }[k];
          if (!bk || !blockTmpl[bk]) continue;
          const subst = { kinds: idx.map((q) => st.kinds[q]), C: idx.map((q) => st.C[q]), F: idx.map((q) => st.F[q]), names: idx.map(String) };
          const d = placementDeviation(subst, blockTmpl[bk]);
          if (d.max_dd > w.max_dd || d.max_turn > w.max_turn) { w = { max_dd: Math.max(w.max_dd, d.max_dd), max_turn: Math.max(w.max_turn, d.max_turn) }; wb = b; }
        }
        const t = it.tolerance; return [w.max_dd <= t.pair_distance_fm && w.max_turn <= t.relative_turn_deg, w, { block: wb }];
      }
      if (it.kind === "placement") {
        const ref = asState(it.state);
        if (ref.kinds.length !== st.kinds.length) return [false, { max_dd: Infinity, max_turn: Infinity }, { why: "nucleon count differs" }];
        const d = placementDeviation(st, ref); const t = it.tolerance;
        return [d.max_dd <= t.pair_distance_fm && d.max_turn <= t.relative_turn_deg, { max_dd: d.max_dd, max_turn: d.max_turn },
          { where_dd: d.where_dd, where_turn: d.where_turn }];
      }
      if (it.kind === "static_v") { const v = vM02(st); return [Math.abs(v - it.value) <= it.tolerance, v]; }
      throw new Error("unknown item " + it.id);
    }
    function deviationOf(it, val) {
      if (it.kind === "placement" || it.id === "pred:rigid-blocks")
        return { pair_distance_fm: val.max_dd, tol_pair_distance_fm: it.tolerance.pair_distance_fm,
          relative_turn_deg: val.max_turn, tol_relative_turn_deg: it.tolerance.relative_turn_deg };
      if (it.kind === "static_v") return { value: val, his: it.value, delta: val - it.value, tolerance: it.tolerance };
      return { value: val, his: it.value, op: it.op, tolerance: it.tolerance };
    }
    function check(nuclide, state, opts = {}) {
      const st = asState(state); const out = [];
      for (const it of stateItems(nuclide)) {
        if (opts.skip && (opts.skip.includes(it.id) || opts.skip.includes(it.kind))) continue;
        const [ok, value, detail] = evalItem(it, st);
        out.push({ item: it.id, source: it.source, ok, value, detail: detail || null, deviation: ok ? null : deviationOf(it, value) });
        if (!ok && opts.stopAtFirst !== false) break;
      }
      return out;
    }
    function path(pathId, nuclide, opts = {}) {
      let tripped = null;
      return {
        get tripped() { return tripped; },
        check(state, step) {
          if (tripped) return tripped;   // a tripped path stays tripped: fix the model, pass a gate, start a new path
          const bad = check(nuclide, state, opts).find((r) => !r.ok);
          if (!bad) return null;
          tripped = { path: pathId, nuclide, model: opts.model || null, step, item: bad.item, source: bad.source,
            deviation: bad.deviation, detail: bad.detail, judge: data.version + " (js)", time: new Date().toISOString() };
          if (opts.onTrip) opts.onTrip(tripped);
          return tripped;
        },
      };
    }
    return { check, path, vM02, minContact, linking, stateItems, placementDeviation, version: data.version };
  }
  const api = { create, quatToMat };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.Tripwire = api;
})(typeof globalThis !== "undefined" ? globalThis : this);
