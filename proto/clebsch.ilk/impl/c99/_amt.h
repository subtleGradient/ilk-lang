/* _amt.h: the c99 tier's per-point arithmetic for clebsch.ilk, shared by its columns. float32, as the GPU tiers;
   the contract is ../../spec.ilk and the float64 law is proto/clebsch/ref/spec.py. */
#ifndef CLEBSCH_AMT_H
#define CLEBSCH_AMT_H
#include <math.h>

/* the energy density of the cell at point v (the cell spans v and its +x, +y, +z neighbours) and its partials by the
   three forward differences, P[0..2] = dE/dD_x n, P[3..5] = dE/dD_y n, P[6..8] = dE/dD_z n. n is one configuration,
   [3][V]. g(s) = f(zeta s)/zeta = 1/4 s (2 - eps) (3/a^2 - 1), g'(s) = 1/2 (3/a^3 - a), a = 1 - eps, eps = zeta s:
   past cavitation (a <= 0) e is +inf and P is not specified. That is form 0. form >= 0.5 takes T00 instead:
   g = min(s, 1/zeta), g' = 1 or 0, finite past cavitation; form < 1.5 (T00) also drops q and its partials. */
static inline float amt_cell_at(const float *n, long V, long N, long v, float h, float zeta, float gamma, float form,
                                float P[9])
{
  const long dx = N * N, dy = N, dz = 1;
  float a[3], b[3], c[3];
  for (int k = 0; k < 3; k++) {
    const float n0 = n[k * V + v];
    a[k] = (n[k * V + v + dx] - n0) / h;
    b[k] = (n[k * V + v + dy] - n0) / h;
    c[k] = (n[k * V + v + dz] - n0) / h;
  }
  const float aa = a[0] * a[0] + a[1] * a[1] + a[2] * a[2], bb = b[0] * b[0] + b[1] * b[1] + b[2] * b[2];
  const float cc = c[0] * c[0] + c[1] * c[1] + c[2] * c[2];
  const float ab = a[0] * b[0] + a[1] * b[1] + a[2] * b[2], bc = b[0] * c[0] + b[1] * c[1] + b[2] * c[2];
  const float ca = c[0] * a[0] + c[1] * a[1] + c[2] * a[2];
  const float s = aa + bb + cc, q = (aa * bb - ab * ab) + (bb * cc - bc * bc) + (cc * aa - ca * ca);
  const float eps = zeta * s, al = 1.0f - eps;
  float g, dg, kq = 1.0f;
  if (form >= 3.5f && form < 4.5f) {            /* 4 AA: q alone */
    g = 0.0f; dg = 0.0f;
  } else if (form < 0.5f || form >= 2.5f) {     /* 0 L, 3 SS, 5 det: infinite past cavitation */
    if (!(al > 0.0f)) { for (int k = 0; k < 9; k++) P[k] = INFINITY; return INFINITY; }
    if (form < 4.5f) {
      g = 0.25f * s * (2.0f - eps) * (3.0f / (al * al) - 1.0f);
      dg = 0.5f * (3.0f / (al * al * al) - al);
      if (form >= 2.5f) kq = 0.0f;
    } else {
      g = 0.5f * s * (2.0f - eps) / (al * al);
      dg = 1.0f / (al * al * al);
    }
  } else {
    g = eps < 1.0f ? s : 1.0f / zeta;
    dg = eps < 1.0f ? 1.0f : 0.0f;
    if (form < 1.5f) kq = 0.0f;
  }
  const float ee = g + kq * q, w2 = 2.0f * (1.0f + 2.0f * gamma * ee);
  for (int k = 0; k < 3; k++) {
    P[k] = w2 * (dg * a[k] + kq * (a[k] * (bb + cc) - ab * b[k] - ca * c[k]));
    P[3 + k] = w2 * (dg * b[k] + kq * (b[k] * (aa + cc) - ab * a[k] - bc * c[k]));
    P[6 + k] = w2 * (dg * c[k] + kq * (c[k] * (aa + bb) - ca * a[k] - bc * b[k]));
  }
  return ee + gamma * ee * ee;
}

static inline int amt_is_cell(long v, long N)        /* has all three forward neighbours */
{
  return v / (N * N) < N - 1 && (v / N) % N < N - 1 && v % N < N - 1;
}

static inline int amt_is_edge(long v, long N)        /* on the boundary, held at the vacuum */
{
  const long i = v / (N * N), j = (v / N) % N, k = v % N;
  return i == 0 || j == 0 || k == 0 || i == N - 1 || j == N - 1 || k == N - 1;
}

/* the gradient at interior point v of one configuration: gather the cell partials (p is [9][V]), divide by h,
   keep the part tangent to n. g gets 3 values. */
static inline void amt_force_at(const float *p, const float *n, long V, long N, long v, float h, float g[3])
{
  if (amt_is_edge(v, N)) { g[0] = g[1] = g[2] = 0.0f; return; }
  const long dx = N * N, dy = N, dz = 1;
  float d = 0.0f;
  for (int k = 0; k < 3; k++) {
    const float own = p[k * V + v] + p[(3 + k) * V + v] + p[(6 + k) * V + v];
    const float back = p[k * V + v - dx] + p[(3 + k) * V + v - dy] + p[(6 + k) * V + v - dz];
    g[k] = (back - own) / h;
    d += g[k] * n[k * V + v];
  }
  for (int k = 0; k < 3; k++) g[k] -= d * n[k * V + v];
}

/* one point's step (see the move column): flag/dt from st, damp from prm. */
static inline void amt_move_at(float *n, float *v, float *na, float *ga, const float *g, long V, long N, long x,
                               float dt, float flag, float damp)
{
  float m[3], vv[3];
  for (int k = 0; k < 3; k++) {
    if (flag != 0.0f) { na[k * V + x] = n[k * V + x]; ga[k * V + x] = g[k * V + x]; }
    else v[k * V + x] = 0.0f;
    vv[k] = v[k * V + x];
    if (damp >= 0.0f) vv[k] *= 1.0f - damp * dt;
    vv[k] -= dt * ga[k * V + x];
    m[k] = na[k * V + x] + dt * vv[k];
  }
  if (amt_is_edge(x, N)) { m[0] = 0.0f; m[1] = 0.0f; m[2] = 1.0f; vv[0] = vv[1] = vv[2] = 0.0f; }
  else {
    const float r = 1.0f / sqrtf(m[0] * m[0] + m[1] * m[1] + m[2] * m[2]);
    m[0] *= r; m[1] *= r; m[2] *= r;
  }
  const float d = vv[0] * m[0] + vv[1] * m[1] + vv[2] * m[2];
  for (int k = 0; k < 3; k++) { n[k * V + x] = m[k]; v[k * V + x] = vv[k] - d * m[k]; }
}

static inline void amt_arrest_one(float *st, float E, float damp, float h)
{
  if (damp >= 0.0f) { st[0] = E; st[2] = 1.0f; }
  else if (E <= st[0]) { st[0] = E; st[1] = fminf(st[1] * 1.01f, h); st[2] = 1.0f; }
  else { st[1] *= 0.5f; st[2] = 0.0f; }
}
#endif
