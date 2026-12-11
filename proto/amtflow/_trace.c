/* topo.trace_cores' inner loop (its Python twin is topo._follow; `python topo.py` holds one to the other).
   Follow a ridge of |w| from p0 along d: step ds, then pull back to the |w|^4 centroid of a small normal disc.
   w: [3][N][N][N] float32, x slowest, periodic, spacing dx. X, D: [cap+1][3], M: [cap+1]. Returns the index of the last
   point; *start = the index the line closed on, or -1 (open: |w| fell below stop, or cap reached). */
#include <math.h>
#include <string.h>
typedef struct { const float *w; long N; double dx, h; double ca[8], sa[8]; } G;

static void tri(const G *g, const double *p, double *v) {
  long i[3], N = g->N; double f[3];
  for (int a = 0; a < 3; a++) { double q = p[a] / g->dx, fl = floor(q); f[a] = q - fl; i[a] = (long)fl; }
  long I[3][2];
  for (int a = 0; a < 3; a++) for (int b = 0; b < 2; b++) I[a][b] = (((i[a] + b) % N) + N) % N;
  v[0] = v[1] = v[2] = 0;
  for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) for (int c = 0; c < 2; c++) {
    double t = (a ? f[0] : 1 - f[0]) * (b ? f[1] : 1 - f[1]) * (c ? f[2] : 1 - f[2]);
    long k = (I[0][a] * N + I[1][b]) * N + I[2][c];
    for (int s = 0; s < 3; s++) v[s] += g->w[s * N * N * N + k] * t;
  }
}

static double ridge(const G *g, double *p, double *d, int iters) {
  double m0 = 0;
  for (int it = 0; it < iters; it++) {
    int k = 0; for (int a = 1; a < 3; a++) if (fabs(d[a]) < fabs(d[k])) k = a;
    double e[3] = {0, 0, 0}, n[3], b[3]; e[k] = 1;
    n[0] = d[1] * e[2] - d[2] * e[1]; n[1] = d[2] * e[0] - d[0] * e[2]; n[2] = d[0] * e[1] - d[1] * e[0];
    double s = sqrt(n[0] * n[0] + n[1] * n[1] + n[2] * n[2]); for (int a = 0; a < 3; a++) n[a] /= s;
    b[0] = d[1] * n[2] - d[2] * n[1]; b[1] = d[2] * n[0] - d[0] * n[2]; b[2] = d[0] * n[1] - d[1] * n[0];
    double c[3] = {0, 0, 0}, sg = 0, dir[3] = {0, 0, 0};
    for (int j = 0; j < 17; j++) {
      double o[3] = {0, 0, 0}, q[3], v[3], r = j == 0 ? 0 : j < 9 ? g->h : 2 * g->h, wt = j == 0 ? 0.5 : j < 9 ? 1 : 2;
      if (j) for (int a = 0; a < 3; a++) o[a] = r * (g->ca[(j - 1) % 8] * n[a] + g->sa[(j - 1) % 8] * b[a]);
      for (int a = 0; a < 3; a++) q[a] = p[a] + o[a];
      tri(g, q, v);
      double m = sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]), gg = m * m * m * m * wt;
      if (j == 0) m0 = m;
      sg += gg; for (int a = 0; a < 3; a++) { c[a] += gg * o[a]; dir[a] += v[a] * m; }
    }
    for (int a = 0; a < 3; a++) c[a] /= sg;
    double cn = sqrt(c[0] * c[0] + c[1] * c[1] + c[2] * c[2]), f = g->h / (cn + 1e-30); if (f > 1) f = 1;
    for (int a = 0; a < 3; a++) p[a] += c[a] * f;
    if (dir[0] * d[0] + dir[1] * d[1] + dir[2] * d[2] > 0) {
      double z = sqrt(dir[0] * dir[0] + dir[1] * dir[1] + dir[2] * dir[2]); for (int a = 0; a < 3; a++) d[a] = dir[a] / z;
    }
  }
  return m0;
}

long amtflow_follow(const float *w, long N, double dx, double h, double ds, double L, double stop, long lag, long cap,
                    const double *p0, const double *d0, double *X, double *D, double *M, long *start) {
  G g = {w, N, dx, h, {0}, {0}};
  for (int j = 0; j < 8; j++) { g.ca[j] = cos(2 * M_PI * j / 8); g.sa[j] = sin(2 * M_PI * j / 8); }
  double p[3], d[3]; memcpy(p, p0, sizeof p); memcpy(d, d0, sizeof d);
  *start = -1;
  M[0] = ridge(&g, p, d, 6); memcpy(X, p, sizeof p); memcpy(D, d, sizeof d);
  for (long n = 1; n <= cap; n++) {
    for (int a = 0; a < 3; a++) p[a] += ds * d[a];
    double m = M[n] = ridge(&g, p, d, 1);
    memcpy(X + 3 * n, p, sizeof p); memcpy(D + 3 * n, d, sizeof d);
    if (!(m >= stop)) return n;
    if (n > lag) {
      double best = 1e300; long j = 0;
      for (long k = 0; k < n - lag; k++) {
        double r = 0; for (int a = 0; a < 3; a++) { double e = X[3 * k + a] - p[a]; e -= L * rint(e / L); r += e * e; }
        if (r < best) { best = r; j = k; }
      }
      if (best < 1.44 * dx * dx && D[3 * j] * d[0] + D[3 * j + 1] * d[1] + D[3 * j + 2] * d[2] > 0.6) { *start = j; return n; }
    }
  }
  return cap;
}
