// The shared, fast trefoil renderer (served at /trefoilgl.js, and as trefoilgl.js in the static export).
// Plain WebGL2, no libraries. /3d, /3d/<nuclide>, /3d/zoo/<card> and /morph all draw with it; /live can import it too.
// UNRATIFIED. OURS: the look is ours (the shapes are the paper's curve or our animation of it).
//
//   const r = TrefoilGL.create(canvas, { preserve, hdr })   // null if WebGL2 is missing: show the WebP fallback
//   r.reserve(n); fill r.inst (STRIDE floats per knot, see F) or call r.pack(i, {...}); r.count = n; r.touch();
//   r.begin([r, g, b, a]); r.draw(view); r.lines(data, nVerts, view); r.end();
//   const loop = TrefoilGL.loop({ canvas, renderer: r, animating: () => bool, frame(dt, quality) { ...draw... } });
//   loop.invalidate()     // something changed while idle
//
// ONE draw call draws every knot: a single tube mesh (rings x sides) is built once per level of detail, and each
// knot is one row of per-instance data (centre, scale, orientation quaternion, b, tube radius, deformation envelope,
// phase, kind, ...). The vertex shader places the trefoil curve, applies the /morph Kelvin-wave / local-induction
// deformation, adds the neighbour pull (a float texture, one row per knot, filled on the CPU by the page), and builds
// the tube from a rotation-minimising frame. Nothing is re-meshed per frame and nothing is allocated per frame.
//
// Colour modes (r.colourMode): "flow" (default, OURS) or "kind" (copper proton, silver neutron, the poster's look).
//   flow: dynamics/SPEC.md section 8, in the vertex shader's flowOf(): hue from the signed vorticity density along the spin axis
//         (sigma * kappa * B.z, sigma = +1 proton, -1 neutron), lightness from the surface speed, a helical sawtooth stripe that runs
//         along +T and shears between the two sides of the tube. OURS, UNRATIFIED (the sign sigma is an open question there).
// HDR: where the display and the browser can show it (see detectHDR), the canvas is rgba16float with extended range
// and the specular glints, the fast flow and the tracers are brighter than SDR white. Otherwise they clamp at 1.
"use strict";
const TrefoilGL = (() => {
  const TAU = Math.PI * 2;
  const STRIDE = 20;
  // floats per knot: c(3) lam | q(4) x y z w | b rad env phase | kind glow speed spin | shade pad pad pad
  const F = { cx: 0, cy: 1, cz: 2, lam: 3, qx: 4, qy: 5, qz: 6, qw: 7, b: 8, rad: 9, env: 10, phase: 11, kind: 12, glow: 13, speed: 14, spin: 15, shade: 16 };
  const R0 = 0.6, AA = 0.4, B0 = 0.3536; // the curve (tex l.179-191) in unit form; B0 is the template's own b

  // ---------------------------------------------------------------------------------------------- shaders
  const VS = `#version 300 es
precision highp float; precision highp int;
layout(location=0) in float a_f;       // along the curve, 0..2pi
layout(location=1) in vec3 a_o;        // template outward direction, knot-local, for b = B0
layout(location=2) in vec3 a_u;        // (along the parameter, around the tube, along the arc length) 0..1
layout(location=3) in vec4 i0;         // centre, lambda
layout(location=4) in vec4 i1;         // orientation quaternion x y z w
layout(location=5) in vec4 i2;         // b, tube radius, deformation envelope, phase
layout(location=6) in vec4 i3;         // kind mix 0 = proton 1 = neutron, glow, speed, spin
layout(location=7) in vec4 i4;         // shade
uniform mat3 R; uniform vec2 scale; uniform vec2 zw;       // zw = (depth slope, perspective slope)
uniform float time, zInv, flatView, ringStep, pullN, usePull, cssPx;
uniform sampler2D pullTex;
out vec3 vN; out vec3 vU; out float vZ; out vec4 vFlow; out vec3 vK; out float vW;
const float R0 = ${R0.toFixed(1)}, AA = ${AA.toFixed(1)}, TAU = 6.28318530718, B0 = ${B0};
vec3 gc; vec4 gq; float gb, glam, genv, gph;
vec3 qrot(vec4 q, vec3 v) { vec3 t = 2.0 * cross(q.xyz, v); return v + q.w * t + cross(q.xyz, t); }
vec3 baseDir(float f, float b) {
  float r = R0 + AA * cos(3.0 * f), rd = -3.0 * AA * sin(3.0 * f);
  return vec3(rd * sin(2.0 * f) + 2.0 * r * cos(2.0 * f), -rd * cos(2.0 * f) + 2.0 * r * sin(2.0 * f), 3.0 * b * cos(3.0 * f));
}
vec3 baseAcc(float f, float b) {
  float r = R0 + AA * cos(3.0 * f), rd = -3.0 * AA * sin(3.0 * f), rdd = -9.0 * AA * cos(3.0 * f), s2 = sin(2.0 * f), c2 = cos(2.0 * f);
  return vec3(rdd * s2 + 4.0 * rd * c2 - 4.0 * r * s2, -rdd * c2 + 4.0 * rd * s2 + 4.0 * r * c2, -9.0 * b * sin(3.0 * f));
}
// knot-local point in units of lambda: the exact trefoil, plus (env > 0) the Kelvin waves and the local-induction push
vec3 localPt(float f, float b, float e, float ph) {
  float s2 = sin(2.0 * f), c2 = cos(2.0 * f), s3 = sin(3.0 * f), c3 = cos(3.0 * f);
  float r = R0 + AA * c3;
  vec3 p = vec3(r * s2, -r * c2, b * s3);
  if (e > 0.0) {
    float rd = -3.0 * AA * s3, rdd = -9.0 * AA * c3;
    vec3 d = vec3(rd * s2 + 2.0 * r * c2, -rd * c2 + 2.0 * r * s2, 3.0 * b * c3);
    vec3 ac = vec3(rdd * s2 + 4.0 * rd * c2 - 4.0 * r * s2, -rdd * c2 + 4.0 * rd * s2 + 4.0 * r * c2, -9.0 * b * s3);
    float sp = length(d); vec3 t = d / sp; float h = length(t.xy);
    vec3 u = vec3(-t.y, t.x, 0.0) / h, w = vec3(-t.z * u.y, t.z * u.x, t.x * u.y - t.y * u.x);
    float a = 0.0, bb = 0.0, q;
    q = 5.0 * f - 3.1 * time + ph * 5.0;  a += 0.09 * cos(q);  bb += 0.09 * sin(q);
    q = 8.0 * f + 7.4 * time + ph * 8.0;  a += 0.05 * cos(q);  bb += 0.05 * sin(q);
    q = 13.0 * f - 14.0 * time + ph * 13.0; a += 0.024 * cos(q); bb += 0.024 * sin(q);
    a += 0.08 * sin(2.0 * f - 2.1 * time + ph);
    float lia = 0.045 * (1.0 + sin(2.7 * time + ph)) / (sp * sp * sp);
    p += e * (a * u + bb * w + lia * cross(d, ac));
  }
  return p;
}
vec3 pullAt(float f) {
  float s = (f - TAU * floor(f / TAU)) / TAU * pullN, j = floor(s), t = s - j;
  int n = int(pullN), j0 = int(j) % n, j1 = (j0 + 1) % n;
  return mix(texelFetch(pullTex, ivec2(j0, gl_InstanceID), 0).xyz, texelFetch(pullTex, ivec2(j1, gl_InstanceID), 0).xyz, t);
}
bool deformed() { return genv > 0.0; }
vec3 worldPt(float f) {
  vec3 p = gc + qrot(gq, localPt(f, gb, genv, gph) * glam);
  if (usePull > 0.5 && genv > 0.0) p += pullAt(f);
  return p;
}
vec3 rotateTo(vec3 a, vec3 b, vec3 x) { vec3 v = cross(a, b); return x * dot(a, b) + cross(v, x) + v * dot(v, x) / (1.0 + dot(a, b)); }

// ---- flow-derived colouring: ONE function. dynamics/SPEC.md section 8 (OURS, UNRATIFIED; the sign sigma is "assigned to match
// mu_n < 0", an open question for Binyamin there). Per tube vertex, at curve parameter f and tube angle theta (from the principal
// normal N towards the binormal B), on the knot's undeformed body-frame centre line in unit-contact units (r' x r'' with R0 = 3/5):
//   h = sigma * kappa * (B . z_body)     signed vorticity density along the spin axis        -> HUE (warm h > 0, cool h < 0, range +-2.1)
//   k = -sigma * kappa * cos(theta)      surface current side, k > 0 runs forward (+T)      -> lightness shift and stripe shear
//   speed = |omega_s e3 x rho| / v_ref   the synchronous spin turns the knot; v_ref = omega_s R_max, R_max = 1 (unit contact), plus
//                                         the page's own |v|/v_ref (0 for a still drawing; /morph and /live supply it)       -> LIGHTNESS
// sigma = +1 proton, -1 neutron. T, N, B are the world frame of the drawn (deformed) filament; kappa and B.z are the undeformed ones.
// out: see the return value
vec4 flowOf(float f, vec3 T, vec3 o, vec3 rho, vec3 e3, float sigma, float extra) {
  vec3 d = baseDir(f, gb), cr = cross(d, baseAcc(f, gb));
  float cl = max(length(cr), 1e-6), kappa = cl / pow(length(d), 3.0);
  vec3 Bb = cr / cl, Bw = qrot(gq, Bb), Nw = normalize(cross(Bw, T));
  float h = sigma * kappa * Bb.z;
  float k = -sigma * kappa * dot(o, Nw);
  float rp = length((rho - e3 * dot(rho, e3)) / max(glam, 1e-6));
  float ratio = rp + extra;
  // x = hue scalar in [-1, 1], y = lightness incl. the shear of the two sides, z = k, w = how fast (for the HDR highlights)
  return vec4(clamp(h / 2.1, -1.0, 1.0), 1.15 * (0.35 + 0.5 * tanh(ratio)) * (1.0 + 0.3 * k / 4.24), k, smoothstep(0.3, 1.0, ratio));
}

void main() {
  gc = i0.xyz; glam = i0.w; gq = i1; gb = i2.x; genv = i2.z; gph = i2.w;
  vec3 T0 = qrot(gq, normalize(baseDir(a_f, B0)));
  vec3 centre = worldPt(a_f), T;
  // a deformed filament's tangent: a forward difference over half a ring (two evaluations of the deformation, not three)
  if (deformed()) { float d = max(0.5 * ringStep, 0.004); T = normalize(worldPt(a_f + d) - centre); }
  else T = qrot(gq, normalize(baseDir(a_f, gb)));
  vec3 o = rotateTo(T0, T, qrot(gq, a_o));
  vec3 pos = centre + i2.y * o;
  vec3 q = R * pos;
  float w = 1.0 - q.z * zw.y;
  gl_Position = vec4(q.xy * scale, -q.z * zw.x * w, w);
  vN = R * o; vU = a_u; vZ = q.z * zInv * (1.0 - flatView);
  vFlow = flowOf(a_f, T, o, centre - gc, qrot(gq, vec3(0.0, 0.0, 1.0)), 1.0 - 2.0 * i3.x, i3.z);
  vK = vec3(i3.x, i3.y, i4.x);
  vW = 2.0 * i2.y * cssPx;                      // the tube's width on screen in CSS pixels: what picks the tier of detail
}`;

  const FS = `#version 300 es
precision highp float;
uniform vec3 colP, colN;
uniform vec4 sh1;   // diffuse base, diffuse gain, specular gain, specular power
uniform vec4 sh2;   // depth shade: a, b, lo, hi
uniform vec4 sh3;   // bands, rim, streak, shade applies to the glint (0/1)
uniform float time, flowMode, hdr, motion, iconic;
in vec3 vN; in vec3 vU; in float vZ; in vec4 vFlow; in vec3 vK; in float vW;
out vec4 o;
// one band-limited sawtooth stripe layer: its edge is one pixel wide and its contrast fades to the mean as it nears one cycle per two pixels
float layer(float ph, out float hd) {
  float fw = fwidth(ph), e = clamp(fw * 1.2, 0.02, 0.5), keep = 1.0 - smoothstep(0.18, 0.40, fw), sp = fract(ph);
  float cut = 1.0 - smoothstep(1.0 - e, 1.0, sp), rise = smoothstep(0.0, max(0.62, 4.0 * e), sp);
  hd = keep * smoothstep(0.55, 0.88, sp) * cut;
  return mix(0.45, rise * cut, keep);
}
void main() {
  vec3 n = normalize(vN), L = normalize(vec3(-0.5, 0.6, 0.65));
  float diff = max(dot(n, L), 0.0);
  float spec = pow(max(dot(n, normalize(L + vec3(0.0, 0.0, 1.0))), 0.0), sh1.w);
  float rr = 1.0 - abs(n.z), rim = rr * rr * sqrt(rr);
  float shade = clamp(sh2.x + vZ * sh2.y, sh2.z, sh2.w) * vK.z;
  vec3 kind = mix(colP, colN, vK.x);
  vec3 col;
  // Semantic level of detail, by the tube's width on screen (CSS px): iconic when small, detailed when large, cross-faded, never popping.
  //   icon     (< ~5 px)  flat colour by kind, a dark outline, no texture, no direction cue
  //   readable (5 - 12)   simple shading, a few big chevrons for the direction of the flow
  //   detail   (> ~14)    the full flow colouring: hue along the knot, speed lightness, six stripes per knot
  float iconMix = iconic * (1.0 - smoothstep(4.0, 7.0, vW));
  float stripeAmt = mix(1.0, smoothstep(4.5, 8.5, vW), iconic);
  float detailMix = mix(1.0, smoothstep(10.0, 18.0, vW), iconic);
  vec3 body, extra = vec3(0.0);
  float sig = 1.0 - 2.0 * vK.x;                       // +1 proton, -1 neutron (the label)
  float lighting = mix(sh1.x + sh1.y * diff, 0.8, 0.6 * iconMix);
  if (flowMode < 0.5) {
    // copper proton, silver neutron
    float band = 1.0 - sh3.x + sh3.x * (0.86 + 0.14 * smoothstep(-0.3, 0.9, sin(6.2831853 * (vU.y * 2.0 + vU.x * 24.0) - time * 5.0)));
    float streak = pow(0.5 + 0.5 * sin(6.2831853 * (vU.x * 3.0) - time * 2.2), 10.0);
    body = kind * lighting * mix(1.0, band, detailMix);
    extra = kind * rim * sh3.y * (0.45 + vK.y) + kind * streak * sh3.z * (0.18 + 0.5 * vK.y) * detailMix;
  } else {
    // flow colour (dynamics/SPEC.md section 8): warm / cool = the sign of the vorticity along the spin axis, lightness = surface speed,
    // stripes that run along +T with a shear between the two sides of the tube. At icon size the hue is the knot's kind sign alone.
    float hh = mix(vFlow.x, sig * 0.85, iconMix), lit = mix(vFlow.y, 0.95, iconMix), kk = vFlow.z, fast = vFlow.w;
    vec3 warm = vec3(1.0, 0.46, 0.10), cool = vec3(0.12, 0.62, 1.0);
    vec3 hue = mix(vec3(0.80, 0.82, 0.86), hh < 0.0 ? cool : warm, smoothstep(0.0, 0.6, abs(hh)));
    hue = mix(hue, kind, 0.08);                       // a faint cue of the kind remains
    // stripe phase 2pi [N s/L + theta/2pi - f t] + 2pi c_k k tau : N = 6 (detail) or 3 (readable), f = 0.5 /s, c_k = 0.3 (OURS display choices);
    // s/L is the arc length fraction, theta the tube angle of the mesh (a parallel-transport frame, continuous round the seam), one helical
    // handedness for both kinds. SPEC's integral of k dt grows without bound and shears the stripes into a fine maze; tau is the bounded
    // stand-in 0.8 sin(0.7 t) (OURS). The profile ramps up slowly and is cut off sharply: an arrow head that leads along the flow.
    float adv = motion * time * 0.5 - 0.3 * kk * 0.8 * sin(0.7 * time) * motion, h6, h3;
    float st6 = layer(6.0 * vU.z + vU.y - adv, h6), st3 = layer(3.0 * vU.z + vU.y - adv, h3);
    float stripe = mix(st3, st6, detailMix), head = mix(h3, h6, detailMix);
    float sf = mix(0.78, 0.55 + 0.5 * stripe, stripeAmt * (0.7 + 0.3 * detailMix));
    body = hue * lighting * lit * sf;
    extra = hue * (0.25 + 0.32 * hdr) * head * fast * (0.6 + 0.6 * diff) * stripeAmt * detailMix + hue * rim * 0.35 * lit * (1.0 - iconMix);
  }
  // a dark outline at icon size: the silhouette is what carries a small knot
  float outline = mix(1.0, smoothstep(0.04, 0.42, abs(n.z)), iconMix);
  body *= outline; extra *= outline;
  vec3 g = vec3(sh1.z * spec * mix(1.0, hdr, 0.85) * (1.0 - iconMix) * outline);
  col = (body + extra) * shade + g * mix(1.0, shade, sh3.w);
  if (hdr <= 1.0) col = min(col, vec3(1.0));
  o = vec4(col, 1.0);
}`;

  const LVS = `#version 300 es
precision highp float;
layout(location=0) in vec3 p; layout(location=1) in float a;
uniform mat3 R; uniform vec2 scale; uniform vec2 zw;
out float A;
void main() { vec3 q = R * p; float w = 1.0 - q.z * zw.y; A = a; gl_Position = vec4(q.xy * scale, -q.z * zw.x * w, w); }`;
  const LFS = `#version 300 es
precision highp float;
in float A; uniform float gain; out vec4 o;
void main() { o = vec4(vec3(0.35, 0.75, 1.0) * A * gain, 0.0); }`;

  const STYLES = {
    // /3d: the paper's trefoils
    viewer: { p: [0.86, 0.55, 0.3], n: [0.56, 0.66, 0.8], sh1: [0.28, 0.75, 0.45, 40], sh2: [0.82, 0.14, 0.6, 1.05], sh3: [0, 0, 0, 0], zk: 1 / 6, wk: 1 / 9 },
    // /morph: the animation
    morph: { p: [0.93, 0.55, 0.27], n: [0.5, 0.68, 0.93], sh1: [0.24, 0.72, 0.4, 48], sh2: [0.86, 0.3, 0.55, 1.15], sh3: [1, 1, 1, 1], zk: 0.9, wk: 1 },
  };

  // ---------------------------------------------------------------------------------------------- HDR
  /** True when the browser can show extended-range colour on this display (Chrome's canvas HDR on an HDR screen). */
  function detectHDR(canvas) {
    try {
      return typeof canvas.configureHighDynamicRange === "function" && matchMedia("(dynamic-range: high)").matches;
    } catch { return false; }
  }

  // ---------------------------------------------------------------------------------------------- template mesh
  const baseP = (f, b) => { const r = R0 + AA * Math.cos(3 * f); return [r * Math.sin(2 * f), -r * Math.cos(2 * f), b * Math.sin(3 * f)]; };
  const baseD = (f, b) => {
    const r = R0 + AA * Math.cos(3 * f), rd = -3 * AA * Math.sin(3 * f), s2 = Math.sin(2 * f), c2 = Math.cos(2 * f);
    return [rd * s2 + 2 * r * c2, -rd * c2 + 2 * r * s2, 3 * b * Math.cos(3 * f)];
  };
  const unit = (v) => { const n = Math.hypot(v[0], v[1], v[2]) || 1; return [v[0] / n, v[1] / n, v[2] / n]; };
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  /** N+1 rings x (M+1) vertices of the unit-radius tube round the (b = B0) trefoil; parallel transport with the leftover twist spread so the seam closes. */
  function templateMesh(N, M) {
    const tg = [], nm = [];
    for (let i = 0; i < N; i++) tg.push(unit(baseD(TAU * i / N, B0)));
    let fr = unit(cross(tg[0], Math.abs(tg[0][2]) < 0.9 ? [0, 0, 1] : [1, 0, 0]));
    for (let i = 0; i < N; i++) { const d = dot(fr, tg[i]); fr = unit([fr[0] - d * tg[i][0], fr[1] - d * tg[i][1], fr[2] - d * tg[i][2]]); nm.push(fr); }
    const d0 = dot(fr, tg[0]), last = unit([fr[0] - d0 * tg[0][0], fr[1] - d0 * tg[0][1], fr[2] - d0 * tg[0][2]]);
    const twist = Math.atan2(dot(cross(last, nm[0]), tg[0]), dot(last, nm[0]));
    // ring N repeats ring 0 with along = 1, so the stripes do not run backwards over the last segment
    // arc length fraction at each ring, for the stripes (fine trapezoids of |r'|)
    const arc = [0], sub = 8;
    for (let i = 0; i < N; i++) {
      let acc = 0;
      for (let t = 0; t < sub; t++) acc += Math.hypot(...baseD(TAU * (i + (t + 0.5) / sub) / N, B0)) * (TAU / N / sub);
      arc.push(arc[i] + acc);
    }
    const verts = new Float32Array((N + 1) * (M + 1) * 7), idx = new Uint16Array(N * M * 6);
    let o = 0, k = 0;
    for (let i = 0; i <= N; i++) {
      const w = i % N, side = cross(tg[w], nm[w]);
      for (let j = 0; j <= M; j++) {
        const q = TAU * j / M + (i < N ? twist * i / N : 0), c = Math.cos(q), s = Math.sin(q);
        verts[o++] = TAU * i / N;
        verts[o++] = nm[w][0] * c + side[0] * s; verts[o++] = nm[w][1] * c + side[1] * s; verts[o++] = nm[w][2] * c + side[2] * s;
        verts[o++] = i / N; verts[o++] = j / M; verts[o++] = arc[i] / arc[N];
      }
      if (i < N) for (let j = 0; j < M; j++) {
        const a = i * (M + 1) + j, c = (i + 1) * (M + 1) + j;
        idx[k++] = a; idx[k++] = c; idx[k++] = a + 1; idx[k++] = a + 1; idx[k++] = c; idx[k++] = c + 1;
      }
    }
    return { verts, idx };
  }
  const RINGS = [32, 48, 64, 80, 96, 128, 160, 200, 260, 320];
  const SIDES = [4, 5, 6, 8, 10, 12, 14];
  const snap = (list, x) => list.find((v) => v >= x) ?? list[list.length - 1];

  // ---------------------------------------------------------------------------------------------- renderer
  function create(canvas, opt = {}) {
    const hdrWanted = opt.hdr === "off" ? false : opt.hdr === "force" ? true : detectHDR(canvas);
    let gl = canvas.getContext("webgl2", {
      alpha: true, antialias: !hdrWanted, depth: true, stencil: false, premultipliedAlpha: true,
      preserveDrawingBuffer: !!opt.preserve, powerPreference: "high-performance",
    });
    if (!gl) return null;
    const r = {
      gl, canvas, STRIDE, F, count: 0, inst: new Float32Array(STRIDE * 64), cap: 64, dirty: true,
      iconic: opt.iconic !== false, style: STYLES.viewer, colourMode: opt.colour === "kind" ? "kind" : "flow", motion: matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 1,
      pullN: 24, pull: new Float32Array(64 * 24 * 4), pullOn: false, pullDirty: false, maxLam: 1,
      hdr: { active: false, wanted: hdrWanted, headroom: 1, how: "" }, lod: 1, stats: { frames: 0, draws: 0, tris: 0, N: 0, M: 0, w: 0, h: 0, res: 1 },
      mesh: null, width: 0, height: 0, lost: false,
    };
    let instCap = 0, prog, lprog, U = {}, LU = {}, vao, mbuf, ibuf, instBuf, pullTex, pullW = 0, pullH = 0, lineBuf, lineCap = 0, msaa = null, resX = -1;

    function compile(vsSrc, fsSrc) {
      const p = gl.createProgram();
      for (const [type, src] of [[gl.VERTEX_SHADER, vsSrc], [gl.FRAGMENT_SHADER, fsSrc]]) {
        const s = gl.createShader(type);
        gl.shaderSource(s, src); gl.compileShader(s);
        if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
        gl.attachShader(p, s);
      }
      gl.linkProgram(p);
      if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
      return p;
    }
    const uniforms = (p, names) => Object.fromEntries(names.map((n) => [n, gl.getUniformLocation(p, n)]));
    function init() {
      prog = compile(VS, FS); lprog = compile(LVS, LFS);
      U = uniforms(prog, ["R", "scale", "zw", "time", "zInv", "flatView", "ringStep", "pullN", "usePull", "cssPx", "iconic", "pullTex", "colP", "colN", "sh1", "sh2", "sh3", "flowMode", "hdr", "motion"]);
      LU = uniforms(lprog, ["R", "scale", "zw", "gain"]);
      vao = gl.createVertexArray(); mbuf = gl.createBuffer(); ibuf = gl.createBuffer(); instBuf = gl.createBuffer(); lineBuf = gl.createBuffer();
      pullTex = gl.createTexture(); pullW = pullH = 0; instCap = 0; r.mesh = null; r.dirty = r.pullDirty = true; lineCap = 0;
      gl.enable(gl.DEPTH_TEST);
      gl.getExtension("EXT_color_buffer_float"); gl.getExtension("EXT_color_buffer_half_float"); // rgba16f render targets (HDR)
    }
    init();
    canvas.addEventListener("webglcontextlost", (e) => { e.preventDefault(); r.lost = true; });
    canvas.addEventListener("webglcontextrestored", () => { r.lost = false; msaa = null; resX = -1; init(); r.onrestore?.(); });

    r.reserve = (n) => {
      if (n <= r.cap) return;
      const cap = Math.max(n, r.cap * 2), inst = new Float32Array(cap * STRIDE);
      inst.set(r.inst); r.inst = inst;
      const pull = new Float32Array(cap * r.pullN * 4); pull.set(r.pull.subarray(0, Math.min(r.pull.length, pull.length))); r.pull = pull;
      r.cap = cap; r.dirty = true;
    };
    r.setPullN = (n) => { if (n !== r.pullN) { r.pullN = n; r.pull = new Float32Array(r.cap * n * 4); pullW = 0; } };
    r.touch = () => { r.dirty = true; };
    r.touchPull = () => { r.pullDirty = true; };
    /** One knot from an object (for pages that set knots once; the animation writes r.inst directly). */
    r.pack = (i, k) => {
      r.reserve(i + 1);
      const a = r.inst, o = i * STRIDE, c = k.c, q = k.q;
      a[o] = c[0]; a[o + 1] = c[1]; a[o + 2] = c[2]; a[o + 3] = k.lam;
      a[o + 4] = q[0]; a[o + 5] = q[1]; a[o + 6] = q[2]; a[o + 7] = q[3];
      a[o + 8] = k.b; a[o + 9] = k.rad; a[o + 10] = k.env ?? 0; a[o + 11] = k.phase ?? 0;
      a[o + 12] = k.kind ?? 0; a[o + 13] = k.glow ?? 0; a[o + 14] = k.speed ?? 0.5; a[o + 15] = k.spin ?? 1;
      a[o + 16] = k.shade ?? 1; a[o + 17] = a[o + 18] = a[o + 19] = 0;
      if (k.lam > r.maxLam || i === 0) r.maxLam = k.lam;
      r.dirty = true;
    };
    r.setStyle = (name) => { r.style = STYLES[name] ?? name; };
    r.setColourMode = (m) => { r.colourMode = m === "kind" ? "kind" : "flow"; };

    function setMesh(N, M) {
      if (r.mesh && r.mesh.N === N && r.mesh.M === M) return;
      const t = templateMesh(N, M);
      gl.bindVertexArray(vao);
      gl.bindBuffer(gl.ARRAY_BUFFER, mbuf); gl.bufferData(gl.ARRAY_BUFFER, t.verts, gl.STATIC_DRAW);
      gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 1, gl.FLOAT, false, 28, 0);
      gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, 28, 4);
      gl.enableVertexAttribArray(2); gl.vertexAttribPointer(2, 3, gl.FLOAT, false, 28, 16);
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ibuf); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, t.idx, gl.STATIC_DRAW);
      gl.bindBuffer(gl.ARRAY_BUFFER, instBuf);
      for (let k = 0; k < 5; k++) { gl.enableVertexAttribArray(3 + k); gl.vertexAttribPointer(3 + k, 4, gl.FLOAT, false, STRIDE * 4, 16 * k); gl.vertexAttribDivisor(3 + k, 1); }
      gl.bindVertexArray(null);
      r.mesh = { N, M, tris: t.idx.length / 3, count: t.idx.length }; r.dirty = true;
      r.stats.N = N; r.stats.M = M;
    }
    /** Rings and sides for this knot count and size on screen. pxPerUnit: screen pixels per world unit. */
    r.chooseLod = (pxPerUnit) => {
      const lam = r.maxLam, lpx = 7.2 * lam * pxPerUnit, rpx = (r.avgRad ?? 0.12) * pxPerUnit;
      let N = lpx / 3.2 * r.lod, M = (rpx < 1.2 ? 4 : rpx < 3 ? 6 : rpx < 7 ? 8 : rpx < 14 ? 10 : 12) * (0.5 + 0.5 * r.lod);
      const budget = 320000 * r.lod / Math.max(1, r.count * 2);        // triangles per knot
      N = Math.min(N, budget / Math.max(M, 1));
      setMesh(snap(RINGS, Math.max(RINGS[0], N)), snap(SIDES, M));
    };

    /** Size the drawing buffer to the canvas: devicePixelRatio capped at 2, times res (the governor's resolution scale). */
    r.fit = (res = 1) => {
      const cw = canvas.clientWidth, ch = canvas.clientHeight;
      let k = Math.min(devicePixelRatio || 1, 2) * res;
      const px = cw * ch * k * k;
      if (px > 4.2e6) k *= Math.sqrt(4.2e6 / px);                       // never more than ~4 megapixels
      const w = Math.max(1, Math.round(cw * k)), h = Math.max(1, Math.round(ch * k));
      r.stats.res = res;
      if (canvas.width !== w || canvas.height !== h || resX !== res) { canvas.width = w; canvas.height = h; resX = res; sizeBuffers(w, h); }
      r.width = w; r.height = h; r.stats.w = w; r.stats.h = h;
      return [w, h];
    };
    function sizeBuffers(w, h) {
      if (!r.hdr.wanted) return;
      try {
        gl.drawingBufferStorage(gl.RGBA16F, w, h);
        if (!r.hdr.active) {
          if (typeof canvas.configureHighDynamicRange === "function") canvas.configureHighDynamicRange({ mode: "extended" });
          r.hdr.active = true; r.hdr.headroom = 2.6; r.hdr.how = opt.hdr === "force" ? "forced (rgba16float, no display check)" : "extended range, rgba16float";
        }
        if (msaa) { gl.deleteRenderbuffer(msaa.color); gl.deleteRenderbuffer(msaa.depth); gl.deleteFramebuffer(msaa.fbo); }
        const fbo = gl.createFramebuffer(), color = gl.createRenderbuffer(), depth = gl.createRenderbuffer(), n = Math.min(4, gl.getParameter(gl.MAX_SAMPLES));
        gl.bindRenderbuffer(gl.RENDERBUFFER, color); gl.renderbufferStorageMultisample(gl.RENDERBUFFER, n, gl.RGBA16F, w, h);
        gl.bindRenderbuffer(gl.RENDERBUFFER, depth); gl.renderbufferStorageMultisample(gl.RENDERBUFFER, n, gl.DEPTH_COMPONENT24, w, h);
        gl.bindFramebuffer(gl.FRAMEBUFFER, fbo);
        gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.RENDERBUFFER, color);
        gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, depth);
        if (gl.checkFramebufferStatus(gl.FRAMEBUFFER) !== gl.FRAMEBUFFER_COMPLETE) throw new Error("rgba16f framebuffer incomplete");
        msaa = { fbo, color, depth, w, h };
      } catch (e) {
        r.hdr.wanted = false; r.hdr.active = false; r.hdr.headroom = 1; r.hdr.how = "SDR (" + e.message + ")"; msaa = null;
        gl.bindFramebuffer(gl.FRAMEBUFFER, null);
      }
    }

    r.begin = (clear) => {
      if (msaa) gl.bindFramebuffer(gl.FRAMEBUFFER, msaa.fbo); else gl.bindFramebuffer(gl.FRAMEBUFFER, null);
      gl.viewport(0, 0, r.width, r.height);
      gl.clearColor(clear[0], clear[1], clear[2], clear[3]); gl.depthMask(true); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      gl.enable(gl.DEPTH_TEST);
    };
    r.end = () => {
      if (msaa) {
        gl.bindFramebuffer(gl.READ_FRAMEBUFFER, msaa.fbo); gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, null);
        gl.blitFramebuffer(0, 0, msaa.w, msaa.h, 0, 0, msaa.w, msaa.h, gl.COLOR_BUFFER_BIT, gl.NEAREST);
        gl.bindFramebuffer(gl.FRAMEBUFFER, null);
      }
      r.stats.frames++;
    };
    /** view: { R: 9 floats column-major, scale: [sx, sy], zk, wk, zInv, flat, time, pxPerUnit } (zk, wk default from the style) */
    r.draw = (view) => {
      if (!r.count || r.lost) return;
      const s = r.style;
      r.chooseLod(view.pxPerUnit ?? 100);
      gl.useProgram(prog);
      gl.uniformMatrix3fv(U.R, false, view.R); gl.uniform2f(U.scale, view.scale[0], view.scale[1]);
      gl.uniform2f(U.zw, view.zk ?? s.zk, view.wk ?? s.wk);
      gl.uniform1f(U.time, view.time ?? 0); gl.uniform1f(U.zInv, view.zInv ?? 1); gl.uniform1f(U.flatView, view.flat ? 1 : 0);
      gl.uniform1f(U.ringStep, TAU / r.mesh.N);
      gl.uniform3fv(U.colP, s.p); gl.uniform3fv(U.colN, s.n);
      gl.uniform4fv(U.sh1, s.sh1); gl.uniform4fv(U.sh2, s.sh2); gl.uniform4fv(U.sh3, s.sh3);
      gl.uniform1f(U.cssPx, (view.pxPerUnit ?? 100) * (canvas.clientWidth > 0 ? canvas.clientWidth / r.width : 1)); gl.uniform1f(U.iconic, r.iconic ? 1 : 0);
      gl.uniform1f(U.flowMode, r.colourMode === "flow" ? 1 : 0); gl.uniform1f(U.hdr, r.hdr.headroom); gl.uniform1f(U.motion, r.motion);
      if (r.dirty) {
        gl.bindBuffer(gl.ARRAY_BUFFER, instBuf);
        if (instCap !== r.cap) { gl.bufferData(gl.ARRAY_BUFFER, r.cap * STRIDE * 4, gl.DYNAMIC_DRAW); instCap = r.cap; }
        gl.bufferSubData(gl.ARRAY_BUFFER, 0, r.inst, 0, r.count * STRIDE);
        r.dirty = false;
      }
      const usePull = r.pullOn && r.count > 0;
      gl.uniform1f(U.pullN, r.pullN); gl.uniform1f(U.usePull, usePull ? 1 : 0);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, pullTex); gl.uniform1i(U.pullTex, 0);
      if (pullW !== r.pullN || pullH < r.count) {
        pullW = r.pullN; pullH = Math.max(r.count, 16);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, pullW, pullH, 0, gl.RGBA, gl.FLOAT, null); r.pullDirty = true;
      }
      if (usePull && r.pullDirty) {
        gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, pullW, r.count, gl.RGBA, gl.FLOAT, r.pull, 0);
        r.pullDirty = false;
      }
      gl.bindVertexArray(vao);
      gl.drawElementsInstanced(gl.TRIANGLES, r.mesh.count, gl.UNSIGNED_SHORT, 0, r.count);
      gl.bindVertexArray(null);
      r.stats.draws = 1; r.stats.tris = r.mesh.tris * r.count;
    };
    /** Line segments (tracers): data = x y z a per vertex, pairs of vertices are one segment; additive, no depth write. */
    r.lines = (data, nVerts, view) => {
      if (!nVerts || r.lost) return;
      const s = r.style;
      gl.useProgram(lprog);
      gl.uniformMatrix3fv(LU.R, false, view.R); gl.uniform2f(LU.scale, view.scale[0], view.scale[1]); gl.uniform2f(LU.zw, view.zk ?? s.zk, view.wk ?? s.wk);
      gl.uniform1f(LU.gain, r.hdr.active ? 1.7 : 1);
      gl.bindBuffer(gl.ARRAY_BUFFER, lineBuf);
      if (data.length * 4 > lineCap) { lineCap = data.length * 4; gl.bufferData(gl.ARRAY_BUFFER, lineCap, gl.DYNAMIC_DRAW); }
      gl.bufferSubData(gl.ARRAY_BUFFER, 0, data, 0, nVerts * 4);
      gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 16, 0);
      gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 1, gl.FLOAT, false, 16, 12);
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.depthMask(false);
      gl.drawArrays(gl.LINES, 0, nVerts);
      gl.disable(gl.BLEND); gl.depthMask(true);
      gl.disableVertexAttribArray(1);
    };
    /** An exact drawing-buffer size, for captures that need one (no devicePixelRatio, no governor). */
    r.size = (w, h) => { canvas.width = w; canvas.height = h; resX = -1; sizeBuffers(w, h); r.width = w; r.height = h; r.stats.w = w; r.stats.h = h; };
    /** Rotation for a yaw and a pitch, column-major, the same turn as /3d always used. */
    r.rotation = (yaw, pitch, out = new Float32Array(9)) => {
      const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
      out[0] = cy; out[1] = cp * sy; out[2] = sp * sy; out[3] = -sy; out[4] = cp * cy; out[5] = sp * cy; out[6] = 0; out[7] = -sp; out[8] = cp;
      return out;
    };
    return r;
  }

  // ---------------------------------------------------------------------------------------------- the loop and the governor
  // A rAF loop that (a) draws nothing while the tab is hidden or the canvas is off screen or nothing moves, (b) never
  // draws faster than 120 Hz, (c) measures how late its frames are and steps a ladder of (resolution, detail, frame
  // rate) down when it cannot keep up and back up, slowly, when there is headroom. The ladder ends at a steady 24 fps
  // and, at the very bottom, a steady 12 fps: a constant slow cadence looks smoother than an erratic fast one.
  function loop(o) {
    const MAXFPS = +new URLSearchParams(location.search).get("maxfps") || o.maxFps || 120;   // ?maxfps=1000: no cap (bench.ts)
    let refresh = 1000 / 60, deltas = [], raf = 0, lastTick = 0, lastDraw = 0, visible = true, onscreen = true, dirty = true;
    let pinned = false, level = 0, rungs = ladder(60), sinceChange = 0, lateIn = 0, drawn = 0, goodRun = 0, blockUp = 0, fails = 0, probe = 0, prevLevel = 0, changedAt = 0;
    const quality = { res: 1, lod: 1, detail: 1, fps: 60, level: 0 };
    const stats = { fps: 0, late: 0, refreshHz: 60, level: 0, hidden: false, changes: [] };
    function ladder(R) {
      const out = [], fpsList = [R, 60, 30, 24, 12].filter((f, i, a) => f <= R + 1 && a.indexOf(f) === i);
      fpsList.forEach((f, k) => {
        const steps = k === 0 ? [1, 0.8, 0.62] : f >= 30 ? [0.9, 0.7, 0.55] : f >= 24 ? [0.7, 0.55] : [0.5];
        for (const res of steps) out.push({ res, fps: f, lod: Math.max(0.35, Math.pow(res, 0.8)) });
      });
      return out;
    }
    const apply = () => {
      const g = rungs[Math.min(level, rungs.length - 1)];
      quality.res = g.res; quality.lod = g.lod; quality.fps = g.fps; quality.level = level; quality.detail = Math.min(1, g.lod * (g.fps >= 60 ? 1 : 0.8));
      stats.level = level;
    };
    apply();
    const forced = new URLSearchParams(location.search).get("rung");    // ?rung=N pins a rung (bench.ts uses ?rung=0)
    if (forced !== null) { pinned = true; level = Math.min(+forced || 0, rungs.length - 1); apply(); }
    const active = () => visible && onscreen && !document.hidden;
    function wake() { if (!raf && active()) { lastTick = 0; raf = requestAnimationFrame(tick); } }
    function setLevel(n, why) {
      n = Math.max(0, Math.min(rungs.length - 1, n));
      if (n === level) return false;
      stats.changes.push([Math.round(performance.now()), level, n, why]); if (stats.changes.length > 20) stats.changes.shift();
      level = n; apply(); sinceChange = 0; lateIn = 0; goodRun = 0; dirty = true;
      return true;
    }
    function tick(now) {
      raf = 0;
      if (!active()) { stats.hidden = true; return; }
      stats.hidden = false;
      const delta = lastTick ? now - lastTick : 0;
      lastTick = now;
      const moving = o.animating?.() || dirty;
      if (!moving) { lastDraw = 0; return; }       // idle: no frame is requested until invalidate()
      raf = requestAnimationFrame(tick);
      // display refresh: the shortest recent gap between callbacks (never faster than MAXFPS)
      if (delta > 0 && delta < 250) {
        deltas.push(delta); if (deltas.length > 90) deltas.shift();
        if (deltas.length >= 30 && (drawn & 31) === 0) {
          const sorted = deltas.slice().sort((a, b) => a - b), est = Math.max(1000 / MAXFPS, sorted[Math.floor(sorted.length * 0.1)]);
          // only ever faster: a slow gap may be our own load, not the display (a 30 Hz display shows up as lateness instead)
          if (est < refresh * 0.92) {
            const hz = Math.round(1000 / est), snapHz = [240, 165, 144, 120, 90, 75, 72, 60, 50, 48, 30].find((v) => Math.abs(v - hz) <= v * 0.06) ?? hz;
            refresh = 1000 / snapHz; stats.refreshHz = snapHz;
            rungs = ladder(Math.min(MAXFPS, snapHz)); level = Math.min(level, rungs.length - 1); apply();
          }
        }
      }
      const interval = 1000 / quality.fps;
      const since = lastDraw ? now - lastDraw : interval;
      if (since < interval - Math.min(2.5, interval * 0.15)) return;       // pace to the rung's frame rate
      const dt = lastDraw ? Math.min(since, 100) / 1000 : 0;
      lastDraw = now; drawn++;
      o.frame(dt, quality);
      dirty = false;
      stats.fps += (1000 / Math.max(since, 1) - stats.fps) * 0.1;
      // governor: count late frames (the rung's cadence missed by 40 %); ignore the warm-up, hitches and the first frames after a change
      // a gap of over 2 s is the tab coming back, not slowness; slower frames than that count as late, or a very slow device would never step down
      if (pinned || drawn < 12 || since > 2000) return;
      sinceChange++;
      const late = since > interval * 1.4 + 1;
      if (late) lateIn++;
      stats.late = lateIn;
      if (sinceChange >= 20 && lateIn >= 5) {
        const bad = lateIn >= 14 || since > interval * 2.2;
        if (probe > 0) { fails++; blockUp = now + Math.min(60000, 6000 * 2 ** fails); probe = 0; setLevel(prevLevel, "probe failed"); }
        else setLevel(level + (bad ? 2 : 1), "late " + lateIn + "/" + sinceChange);
      } else if (sinceChange >= 40 && lateIn === 0) {
        if (probe > 0) { probe--; if (!probe) fails = Math.max(0, fails - 1); }
        goodRun++;
        if (goodRun >= 150 && now > blockUp && level > 0 && now - changedAt > 2500) { prevLevel = level; probe = 60; changedAt = now; setLevel(level - 1, "headroom"); }
      } else if (sinceChange >= 40) { goodRun = 0; lateIn = Math.max(0, lateIn - 1); sinceChange = 20; }
    }
    // visibility: hidden tab, collapsed or scrolled-away iframe, display:none
    const io = typeof IntersectionObserver === "function" ? new IntersectionObserver((e) => { onscreen = e[e.length - 1].isIntersecting; if (onscreen) { dirty = true; wake(); } }, { threshold: 0 }) : null;
    io?.observe(o.canvas);
    document.addEventListener("visibilitychange", () => { if (!document.hidden) { dirty = true; wake(); } });
    addEventListener("resize", () => { dirty = true; wake(); });
    wake();
    return {
      quality, stats, rungs: () => rungs,
      invalidate() { dirty = true; wake(); },
      stop() { io?.disconnect(); if (raf) cancelAnimationFrame(raf); raf = 0; visible = false; },
      /** pin a rung (for tests and screenshots); -1 returns control to the governor */
      pin(n) { pinned = n >= 0; if (pinned) { level = Math.min(n, rungs.length - 1); apply(); dirty = true; wake(); } },
    };
  }

  /** unit quaternion [x, y, z, w] of a 3x3 rotation given as rows (the world coordinates of a frame's columns) */
  function quatOf(m) {
    const [[a, b, c], [d, e, f], [g, h, i]] = m, t = a + e + i;
    let q;
    if (t > 0) { const s = 2 * Math.sqrt(t + 1); q = [(h - f) / s, (c - g) / s, (d - b) / s, s / 4]; }
    else if (a > e && a > i) { const s = 2 * Math.sqrt(1 + a - e - i); q = [s / 4, (b + d) / s, (c + g) / s, (h - f) / s]; }
    else if (e > i) { const s = 2 * Math.sqrt(1 + e - a - i); q = [(b + d) / s, s / 4, (f + h) / s, (c - g) / s]; }
    else { const s = 2 * Math.sqrt(1 + i - a - e); q = [(c + g) / s, (f + h) / s, s / 4, (d - b) / s]; }
    const n = Math.hypot(q[0], q[1], q[2], q[3]);
    return [q[0] / n, q[1] / n, q[2] / n, q[3] / n];
  }

  return { create, loop, STYLES, STRIDE, F, detectHDR, quatOf, TAU };
})();
