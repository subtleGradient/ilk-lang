// The day photo, drawn with arithmetic so that the page needs no image file and the tests see the page's own pixels: a lake
// under summer clouds. Its clouds are all brighter than 160 on purpose: × 1.6 takes every one of them past 255, which is what
// the third chapter is about.
'use strict';
function scene(W, H) {
  const px = new Uint8ClampedArray(W * H * 4), clamp = (x) => (x < 0 ? 0 : x > 1 ? 1 : x), mix = (a, b, t) => a + (b - a) * t;
  const step = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
  const hash = (x, y) => { let h = Math.imul(x, 374761393) + Math.imul(y, 668265263) | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
  const noise = (x, y) => {
    const i = Math.floor(x), j = Math.floor(y), u = x - i, v = y - j, a = u * u * (3 - 2 * u), b = v * v * (3 - 2 * v);
    return mix(mix(hash(i, j), hash(i + 1, j), a), mix(hash(i, j + 1), hash(i + 1, j + 1), a), b);
  };
  const fbm = (x, y, n) => { let s = 0, a = 0.5; for (let k = 0; k < n; k++) { s += a * noise(x, y); x = x * 2.03 + 17.1; y = y * 2.03 + 9.2; a *= 0.5; } return s; };
  const LAKE = 0.70, SUN = [0.77, 0.17];
  // clouds: thick where the noise is high, in two banks; lit from the sun's side
  const cloud = (x, y) => {
    const p = y / (0.32 + y), bank = Math.exp(-(((x - 0.30) / 0.27) ** 2) - (((y - 0.27) / 0.125) ** 2)) * 0.42 + Math.exp(-(((x - 0.80) / 0.20) ** 2) - (((y - 0.42) / 0.07) ** 2)) * 0.36;
    return fbm(x * 6.2, p * 13, 6) + bank - 0.66;
  };
  const sky = (x, y) => {
    const t = clamp(y / LAKE), c = [mix(62, 190, t ** 1.15), mix(126, 217, t ** 0.95), mix(204, 238, t ** 0.8)];
    const d = Math.hypot((x - SUN[0]) * W / H, y - SUN[1]), glow = 0.62 * Math.exp(-d * 5.5) + 0.3 * Math.exp(-d * 1.9);
    for (let i = 0; i < 3; i++) c[i] = mix(c[i], [255, 252, 238][i], clamp(glow));
    const k = cloud(x, y);
    if (k > 0) {
      const lit = clamp(0.62 + 3.1 * (k - cloud(x + 0.012, y - 0.02)) - 0.55 * step(0, 0.42, k) * step(0.1, 0.5, y)), a = step(0, 0.09, k);
      const s = [mix(172, 255, lit), mix(182, 252, lit), mix(200, 246, lit)];
      for (let i = 0; i < 3; i++) c[i] = mix(c[i], s[i], a);
    }
    const disc = 1 - step(0.030, 0.034, d);
    for (let i = 0; i < 3; i++) c[i] = mix(c[i], [255, 255, 250][i], disc);
    return c;
  };
  // three ridges, far to near: height, colour, and how much the grain of the ground shows
  const ridges = [
    { y: (x) => 0.565 - 0.17 * fbm(x * 3.1 + 4, 1.5, 6), c: [138, 165, 192], g: 10 },
    { y: (x) => 0.645 - 0.15 * fbm(x * 4.2 + 11, 7.5, 6), c: [96, 131, 143], g: 16 },
    { y: (x) => 0.705 - 0.10 * fbm(x * 5.4 + 21, 3.5, 5) - 0.012 * Math.abs(((x * 74) % 1 + 1) % 1 - 0.5) * 2 * step(0.35, 0.6, fbm(x * 9, 40, 2)), c: [58, 88, 62], g: 26 },
  ].map((r) => ({ ...r, at: Float32Array.from({ length: W }, (_, i) => r.y((i + 0.5) / W)) }));
  const land = (i, x, y) => {
    let c = null;
    for (const r of ridges) if (y > r.at[i]) { const n = (fbm(x * 40, y * 90, 3) - 0.45) * r.g, d = clamp((y - r.at[i]) * 6); c = r.c.map((v, k) => v + n + d * [6, 10, 4][k]); }
    return c;
  };
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
    const x = (i + 0.5) / W, y = (j + 0.5) / H;
    let c;
    if (y < LAKE) c = land(i, x, y) || sky(x, y);
    else {                                                                        // the lake: the scene upside down, pulled sideways by ripples
      const d = (y - LAKE) / (1 - LAKE), r = (fbm(x * 9, d * 60 + 3, 3) - 0.44) * (0.012 + 0.05 * d), yy = clamp(LAKE - (y - LAKE) * 1.45 + r * 1.6), xx = clamp(x + r * 0.4);
      const up = land(Math.min(W - 1, Math.floor(xx * W)), xx, yy) || sky(xx, yy), dark = 0.80 - 0.2 * d;
      const glint = step(0.62, 0.75, noise(x * 130, d * 95)) * Math.exp(-(((x - SUN[0]) / (0.035 + 0.06 * d)) ** 2)) * 0.8;
      c = up.map((v, k) => mix(v * dark + [2, 12, 20][k], [255, 253, 240][k], glint));
    }
    const o = 4 * (j * W + i);
    px[o] = c[0]; px[o + 1] = c[1]; px[o + 2] = c[2]; px[o + 3] = 255;
  }
  return px;
}
if (typeof module !== 'undefined') module.exports = { scene };
