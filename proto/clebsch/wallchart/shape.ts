// The overall shape of a trefoil arrangement: principal axes of its mass distribution, and β₂ / γ from them.
// Mass is spread evenly along each nucleon's curve (arc length), so a nucleon's own size is included.
export interface Trefoil { kind: "p" | "n"; centre: number[]; frame: number[][]; b_u: number; scale_fm: number; r_t_fm: number }
export interface Shape3 {
  /** semi-axes in fm of the uniform ellipsoid with the same second moments: longest, middle, shortest */
  axes: [number, number, number];
  beta: number; gamma: number; rms: number;
  /** rows: longest axis, shortest axis, their cross product. A proper rotation, so handedness is kept. */
  view: number[][]; mean: number[];
}

const R0 = 0.6, A = 0.4; // the paper's curve, unit-contact form (tex l.179-191)
const own = new Map<string, number[]>();
/** Diagonal second moment of one trefoil in its own frame (it is diagonal by the curve's symmetry). */
function selfMoment(b: number, scale: number): number[] {
  const key = `${b},${scale}`;
  let m = own.get(key);
  if (m) return m;
  const sum = [0, 0, 0];
  let length = 0;
  for (let i = 0; i < 720; i++) {
    const f = (2 * Math.PI * i) / 720, r = R0 + A * Math.cos(3 * f);
    const x = [scale * r * Math.sin(2 * f), -scale * r * Math.cos(2 * f), scale * b * Math.sin(3 * f)];
    const ds = Math.hypot(-3 * A * Math.sin(3 * f), 2 * r, 3 * b * Math.cos(3 * f));
    for (let k = 0; k < 3; k++) sum[k] += ds * x[k] * x[k];
    length += ds;
  }
  own.set(key, (m = sum.map((v) => v / length)));
  return m;
}

/** Eigenvalues and eigenvectors (columns) of a symmetric 3×3 matrix, by Jacobi rotations. */
function jacobi(S: number[][]): [number[], number[][]] {
  const a = S.map((r) => [...r]), v = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
  for (let sweep = 0; sweep < 30; sweep++)
    for (const [p, q] of [[0, 1], [0, 2], [1, 2]]) {
      if (Math.abs(a[p][q]) < 1e-12) continue;
      const th = 0.5 * Math.atan2(2 * a[p][q], a[q][q] - a[p][p]), c = Math.cos(th), s = Math.sin(th);
      for (let k = 0; k < 3; k++) { const x = a[k][p], y = a[k][q]; a[k][p] = c * x - s * y; a[k][q] = s * x + c * y; }
      for (let k = 0; k < 3; k++) { const x = a[p][k], y = a[q][k]; a[p][k] = c * x - s * y; a[q][k] = s * x + c * y; }
      for (let k = 0; k < 3; k++) { const x = v[k][p], y = v[k][q]; v[k][p] = c * x - s * y; v[k][q] = s * x + c * y; }
    }
  return [[a[0][0], a[1][1], a[2][2]], v];
}

export function shapeOf(trefoils: Trefoil[]): Shape3 {
  const n = trefoils.length, mean = [0, 1, 2].map((k) => trefoils.reduce((s, t) => s + t.centre[k], 0) / n);
  const S = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
  for (const t of trefoils) {
    const c = t.centre.map((x, k) => x - mean[k]), m = selfMoment(t.b_u, t.scale_fm), F = t.frame;
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++)
      S[i][j] += (c[i] * c[j] + F[i][0] * F[j][0] * m[0] + F[i][1] * F[j][1] * m[1] + F[i][2] * F[j][2] * m[2]) / n;
  }
  const [lambda, v] = jacobi(S);
  const order = [0, 1, 2].sort((i, j) => lambda[j] - lambda[i]);
  const axes = order.map((i) => Math.sqrt(5 * Math.max(0, lambda[i]))) as [number, number, number];
  // R_k = R(1 + √(5/4π) β cos(γ − 2πk/3)): γ = 0 prolate, 60° oblate
  const mid = (axes[0] + axes[1] + axes[2]) / 3, [dL, dM, dS] = axes.map((a) => a / mid - 1);
  const u = dL, w = (dM - dS) / Math.sqrt(3);
  const e1 = [0, 1, 2].map((k) => v[k][order[0]]), e2 = [0, 1, 2].map((k) => v[k][order[2]]);
  const e3 = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]];
  return {
    axes, beta: Math.hypot(u, w) / Math.sqrt(5 / (4 * Math.PI)), gamma: (Math.atan2(w, u) * 180) / Math.PI,
    rms: Math.sqrt(lambda[0] + lambda[1] + lambda[2]), view: [e1, e2, e3], mean,
  };
}

// ------------------------------------------------------------------ the heavy-nucleus picture

export const HEAVY_A = 40;
/** Every heavy picture covers the same field, so sizes compare between nuclides and rounds. */
export const FIELD = { w: 26, h: 18.5, slab: 2.0, tube: 2.0 };
/** Below 1 only if a shape would not fit the field. */
export const fieldScale = ([L, M, S]: number[]) => Math.min(1, FIELD.w / 2 / (L + 0.6), FIELD.h / 2 / (Math.max(M, S) + 0.6));
