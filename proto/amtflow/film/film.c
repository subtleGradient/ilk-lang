/* film.c: the volume work of the story film, on the CPU (gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC).
   All grids are C order, axis 0 = x. Lengths inside a call are in voxels of the fine region unless stated. See engine.py. */
#include <math.h>
#include <stdlib.h>
#include <string.h>

typedef float v4 __attribute__((vector_size(16)));
static inline float clampf(float x, float a, float b) { return x < a ? a : x > b ? b : x; }
static inline int imin(int a, int b) { return a < b ? a : b; }
static inline int imax(int a, int b) { return a > b ? a : b; }

/* trilinear sample of one scalar volume, clamped at the region's edge */
static inline float tri(const float *V, const int *n, float x, float y, float z) {
    x = clampf(x, 0, n[0] - 1.001f); y = clampf(y, 0, n[1] - 1.001f); z = clampf(z, 0, n[2] - 1.001f);
    int i = (int)x, j = (int)y, k = (int)z;
    float a = x - i, b = y - j, c = z - k;
    long sx = (long)n[1] * n[2], sy = n[2], p = i * sx + j * sy + k;
    float c00 = V[p] + c * (V[p + 1] - V[p]), c01 = V[p + sy] + c * (V[p + sy + 1] - V[p + sy]);
    float c10 = V[p + sx] + c * (V[p + sx + 1] - V[p + sx]), c11 = V[p + sx + sy] + c * (V[p + sx + sy + 1] - V[p + sx + sy]);
    float d0 = c00 + b * (c01 - c00), d1 = c10 + b * (c11 - c10);
    return d0 + a * (d1 - d0);
}

static inline v4 tri4(const v4 *V, const int *n, float x, float y, float z) {
    x = clampf(x, 0, n[0] - 1.001f); y = clampf(y, 0, n[1] - 1.001f); z = clampf(z, 0, n[2] - 1.001f);
    int i = (int)x, j = (int)y, k = (int)z;
    float a = x - i, b = y - j, c = z - k;
    long sx = (long)n[1] * n[2], sy = n[2], p = i * sx + j * sy + k;
    v4 c00 = V[p] + c * (V[p + 1] - V[p]), c01 = V[p + sy] + c * (V[p + sy + 1] - V[p + sy]);
    v4 c10 = V[p + sx] + c * (V[p + sx + 1] - V[p + sx]), c11 = V[p + sx + sy] + c * (V[p + sx + sy + 1] - V[p + sx + sy]);
    v4 d0 = c00 + b * (c01 - c00), d1 = c10 + b * (c11 - c10);
    return d0 + a * (d1 - d0);
}

/* Where was the fluid now at each coarse voxel, at the stored frames before and after? u0, u1: [3][m] velocities in voxels of the
   coarse grid per unit time; the velocity in between is their linear blend. a in [0,1] is the place in the interval of length dt.
   out: [m][6], displacement to the earlier frame, then to the later one. Midpoint rule with `sub` steps each. on: work only where nonzero (NULL: everywhere). */
void flow_map(const float *u0, const float *u1, const int *m, float a, float dt, int sub, const unsigned char *on, float *out) {
    long M = (long)m[0] * m[1] * m[2];
#pragma omp parallel for collapse(2) schedule(static)
    for (int i = 0; i < m[0]; i++) for (int j = 0; j < m[1]; j++) for (int k = 0; k < m[2]; k++) {
        float *o = out + 6 * (((long)i * m[1] + j) * m[2] + k);
        if (on && !on[((long)i * m[1] + j) * m[2] + k]) { for (int c = 0; c < 6; c++) o[c] = 0; continue; }
        for (int dir = 0; dir < 2; dir++) {
            float p[3] = {i, j, k}, s = a, h = (dir ? (1 - a) : -a) / sub;
            for (int q = 0; q < sub; q++) {
                float v[3], pm[3], sm = s + h / 2;
                for (int c = 0; c < 3; c++) v[c] = (1 - s) * tri(u0 + c * M, m, p[0], p[1], p[2]) + s * tri(u1 + c * M, m, p[0], p[1], p[2]);
                for (int c = 0; c < 3; c++) pm[c] = p[c] + v[c] * h * dt / 2;
                for (int c = 0; c < 3; c++) v[c] = (1 - sm) * tri(u0 + c * M, m, pm[0], pm[1], pm[2]) + sm * tri(u1 + c * M, m, pm[0], pm[1], pm[2]);
                for (int c = 0; c < 3; c++) p[c] += v[c] * h * dt;
                s += h;
            }
            o[3 * dir] = p[0] - i; o[3 * dir + 1] = p[1] - j; o[3 * dir + 2] = p[2] - k;
        }
    }
}

/* blend two stored frames of a scalar along the flow: out(x) = (1-a) f0(x + d0) + a f1(x + d1).
   The map lives on the coarse grid; r = coarse voxels per fine voxel. */
void flow_blend(const float *f0, const float *f1, const int *n, const float *map, const int *m, float r, float a, const unsigned char *on, float *out) {
#pragma omp parallel for collapse(2) schedule(dynamic, 8)
    for (int i = 0; i < n[0]; i++) for (int j = 0; j < n[1]; j++) for (int k = 0; k < n[2]; k++) {
        if (on && !on[((long)imin(m[0] - 1, (int)(i * r)) * m[1] + imin(m[1] - 1, (int)(j * r))) * m[2] + imin(m[2] - 1, (int)(k * r))]) { out[((long)i * n[1] + j) * n[2] + k] = 0; continue; }
        float x = clampf(i * r, 0, m[0] - 1.001f), y = clampf(j * r, 0, m[1] - 1.001f), z = clampf(k * r, 0, m[2] - 1.001f);
        int I = (int)x, J = (int)y, K = (int)z; float A = x - I, B = y - J, C = z - K, d[6];
        long sx = 6L * m[1] * m[2], sy = 6L * m[2], p = I * sx + J * sy + 6L * K;
        for (int c = 0; c < 6; c++) {
            const float *q = map + p + c;
            float c0 = (q[0] + C * (q[6] - q[0])) * (1 - B) + B * (q[sy] + C * (q[sy + 6] - q[sy]));
            float c1 = (q[sx] + C * (q[sx + 6] - q[sx])) * (1 - B) + B * (q[sx + sy] + C * (q[sx + sy + 6] - q[sx + sy]));
            d[c] = (c0 + A * (c1 - c0)) / r;
        }
        out[((long)i * n[1] + j) * n[2] + k] = (1 - a) * tri(f0, n, i + d[0], j + d[1], k + d[2]) + a * tri(f1, n, i + d[3], j + d[4], k + d[5]);
    }
}

/* Pack the volume the ray marcher reads: (x, light, dye, m). x = place of w on the log scale [lo, hi] -> [0,1]; light = a
   directional-derivative shade towards the lamp L (unit vector); dye in [0,1] picks the colour; m = the medium, already in [0,1]. */
void pack(const float *w, const float *dye, const float *med, const int *n, float lo, float hi, const float *L, float reach, v4 *out) {
    long N = (long)n[0] * n[1] * n[2];
    float *x = malloc(N * sizeof(float)), s = 1 / logf(hi / lo);
#pragma omp parallel for schedule(static)
    for (long p = 0; p < N; p++) x[p] = w[p] <= lo ? 0 : fminf(1.0f, s * logf(w[p] / lo));
#pragma omp parallel for collapse(2) schedule(static)
    for (int i = 0; i < n[0]; i++) for (int j = 0; j < n[1]; j++) for (int k = 0; k < n[2]; k++) {
        long p = ((long)i * n[1] + j) * n[2] + k;
        float l = 1;
        if (x[p] > 0.02f) {
            float a = tri(x, n, i + reach * L[0], j + reach * L[1], k + reach * L[2]);
            float b = tri(x, n, i + 2.5f * reach * L[0], j + 2.5f * reach * L[1], k + 2.5f * reach * L[2]);
            l = clampf(0.55f + 1.5f * (x[p] - a) + 0.8f * (x[p] - b), 0.08f, 2.2f);
        }
        out[p] = (v4){x[p], l, dye ? dye[p] : 0, med ? med[p] : 0};
    }
    free(x);
}

#define LUT 256
/* March every pixel. cam: pos(3) right(3) up(3) fwd(3) in region voxels, then tan(fov_y/2). lutA, lutB: [LUT][4] colour and
   density per voxel for dye 0 and 1; lutM for the medium. clip: plane n.x < d is kept (n = 0: none). img: [H][W][4], the last is the
   light that still gets through. */
void march(const v4 *V, const int *n, const float *cam, const float *lutA, const float *lutB, const float *lutM, const float *clip,
           float ds, int W, int H, float *img) {
    enum { B = 8 };
    int b[3] = {(n[0] + B - 1) / B, (n[1] + B - 1) / B, (n[2] + B - 1) / B};
    unsigned char *occ = calloc((size_t)b[0] * b[1] * b[2], 1);
    float xmin = 1, mmin = 1;
    for (int i = LUT - 1; i >= 0; i--) { if (lutA[4 * i + 3] > 1e-5f || lutB[4 * i + 3] > 1e-5f) xmin = i / (LUT - 1.0f); if (lutM[4 * i + 3] > 1e-5f) mmin = i / (LUT - 1.0f); }
#pragma omp parallel for collapse(3) schedule(static)
    for (int I = 0; I < b[0]; I++) for (int J = 0; J < b[1]; J++) for (int K = 0; K < b[2]; K++) {
        int on = 0;
        for (int i = I * B; i <= imin(I * B + B, n[0] - 1) && !on; i++) for (int j = J * B; j <= imin(J * B + B, n[1] - 1) && !on; j++)
            for (int k = K * B; k <= imin(K * B + B, n[2] - 1); k++) {
                v4 q = V[((long)i * n[1] + j) * n[2] + k];
                if (q[0] >= xmin || q[3] >= mmin) { on = 1; break; }
            }
        occ[((long)I * b[1] + J) * b[2] + K] = on;
    }
    const float *o = cam, *R = cam + 3, *U = cam + 6, *F = cam + 9; float tf = cam[12];
#pragma omp parallel for schedule(dynamic, 4)
    for (int py = 0; py < H; py++) for (int px = 0; px < W; px++) {
        float sx = (2 * (px + 0.5f) - W) / H * tf, sy = (H - 2 * (py + 0.5f)) / H * tf, d[3], inv = 0;
        for (int c = 0; c < 3; c++) { d[c] = F[c] + sx * R[c] + sy * U[c]; inv += d[c] * d[c]; }
        inv = 1 / sqrtf(inv);
        float t0 = 0, t1 = 1e9f;
        for (int c = 0; c < 3; c++) {
            d[c] *= inv; if (fabsf(d[c]) < 1e-7f) d[c] = 1e-7f;
            float a = (0 - o[c]) / d[c], e = (n[c] - 1.01f - o[c]) / d[c];
            if (a > e) { float q = a; a = e; e = q; }
            t0 = fmaxf(t0, a); t1 = fminf(t1, e);
        }
        float *q = img + 4 * ((long)py * W + px), T = 1, C[3] = {0, 0, 0};
        int clipped = clip[0] != 0 || clip[1] != 0 || clip[2] != 0;
        float t = t0 + ds * 0.5f;
        while (t < t1 && T > 0.004f) {
            float x = o[0] + t * d[0], y = o[1] + t * d[1], z = o[2] + t * d[2];
            int I = (int)x / B, J = (int)y / B, K = (int)z / B;
            if (!occ[((long)I * b[1] + J) * b[2] + K]) {                    /* leave an empty block in one step */
                float e = 1e9f;
                for (int c = 0; c < 3; c++) {
                    int Q = c == 0 ? I : c == 1 ? J : K; float P = c == 0 ? x : c == 1 ? y : z;
                    float w = ((d[c] > 0 ? (Q + 1) * B : Q * B) - P) / d[c];
                    e = fminf(e, w);
                }
                t += fmaxf(e, 0) + 0.02f + 0 * ds; continue;
            }
            float keep = clipped ? clampf(0.5f * (clip[3] - clip[0] * x - clip[1] * y - clip[2] * z), 0, 1) : 1;
            if (keep <= 0) { t += ds; continue; }
            v4 s = tri4(V, n, x, y, z);
            float g = clampf(s[0], 0, 1) * (LUT - 1), h = clampf(s[3], 0, 1) * (LUT - 1);
            int gi = (int)g, hi = (int)h;
            const float *a = lutA + 4 * gi, *c = lutB + 4 * gi, *m = lutM + 4 * hi;
            float D = clampf(s[2], 0, 1), dn = a[3] + D * (c[3] - a[3]), dm = m[3] * keep, dt; dn *= keep; dt = dn + dm;
            if (dt > 1e-6f) {
                float al = 1 - expf(-dt * ds), w = T * al / dt;
                for (int k = 0; k < 3; k++) C[k] += w * (dn * s[1] * (a[k] + D * (c[k] - a[k])) + dm * m[k]);
                T *= 1 - al;
            }
            t += ds;
        }
        q[0] = C[0]; q[1] = C[1]; q[2] = C[2]; q[3] = T;
    }
    free(occ);
}

/* light left between each point and the camera (for tracers behind the knot) */
void shade_points(const v4 *V, const int *n, const float *cam, const float *lutA, const float *lutM, const float *P, int np, float ds, float *out) {
#pragma omp parallel for schedule(dynamic, 16)
    for (int i = 0; i < np; i++) {
        float d[3], l = 0, tau = 0;
        for (int c = 0; c < 3; c++) { d[c] = cam[c] - P[3 * i + c]; l += d[c] * d[c]; }
        l = sqrtf(l);
        for (int c = 0; c < 3; c++) d[c] /= l;
        for (float t = ds; t < l && tau < 5; t += ds) {
            float x = P[3 * i] + t * d[0], y = P[3 * i + 1] + t * d[1], z = P[3 * i + 2] + t * d[2];
            if (x < 0 || y < 0 || z < 0 || x > n[0] - 1 || y > n[1] - 1 || z > n[2] - 1) break;
            v4 s = tri4(V, n, x, y, z);
            tau += ds * (lutA[4 * (int)(clampf(s[0], 0, 1) * (LUT - 1)) + 3] + lutM[4 * (int)(clampf(s[3], 0, 1) * (LUT - 1)) + 3]);
        }
        out[i] = expf(-tau);
    }
}

/* soft line segments, added, or (top = 1) the brightest kept, so that joints do not bead: S = [ns][8]: x0 y0 x1 y1 (pixels), width (sigma, pixels), r g b per pixel at the centre line */
void segments(const float *S, int ns, int W, int H, int top, float *img) {
#pragma omp parallel
    {
        int id = 0, nt = 1;
#ifdef _OPENMP
        extern int omp_get_thread_num(void), omp_get_num_threads(void); id = omp_get_thread_num(); nt = omp_get_num_threads();
#endif
        int Y0 = (long)H * id / nt, Y1 = (long)H * (id + 1) / nt;          /* each thread owns a band of rows */
        for (int i = 0; i < ns; i++) {
            const float *s = S + 8 * i; float r = 3 * s[4];
            float ax = s[0], ay = s[1], bx = s[2] - ax, by = s[3] - ay, l2 = bx * bx + by * by + 1e-9f, k = 0.5f / (s[4] * s[4]);
            int y0 = imax(Y0, (int)floorf(fminf(s[1], s[3]) - r)), y1 = imin(Y1 - 1, (int)ceilf(fmaxf(s[1], s[3]) + r));
            int x0 = imax(0, (int)floorf(fminf(s[0], s[2]) - r)), x1 = imin(W - 1, (int)ceilf(fmaxf(s[0], s[2]) + r));
            for (int y = y0; y <= y1; y++) for (int x = x0; x <= x1; x++) {
                float px = x + .5f - ax, py = y + .5f - ay, t = clampf((px * bx + py * by) / l2, 0, 1), dx = px - t * bx, dy = py - t * by;
                float e = k * (dx * dx + dy * dy);
                if (e > 4.5f) continue;
                e = expf(-e); float *q = img + 4 * ((long)y * W + x);
                if (top) for (int k = 0; k < 3; k++) q[k] = fmaxf(q[k], e * s[5 + k]);
                else { q[0] += e * s[5]; q[1] += e * s[6]; q[2] += e * s[7]; }
            }
        }
    }
}

/* maximum along a direction, for the wall of small pictures: rays through the region centre, size pixels of `px` voxels */
void mip(const float *w, const int *n, const float *R, const float *U, const float *F, float px, int size, float *out) {
    float half = 0.5f * sqrtf((float)n[0] * n[0] + (float)n[1] * n[1] + (float)n[2] * n[2]);
#pragma omp parallel for schedule(static)
    for (int y = 0; y < size; y++) for (int x = 0; x < size; x++) {
        float a = (x + .5f - size / 2.f) * px, b = (size / 2.f - y - .5f) * px, m = 0;
        for (float t = -half; t < half; t += 0.6f) {
            float p[3];
            for (int c = 0; c < 3; c++) p[c] = 0.5f * (n[c] - 1) + a * R[c] + b * U[c] + t * F[c];
            if (p[0] < 0 || p[1] < 0 || p[2] < 0 || p[0] > n[0] - 1 || p[1] > n[1] - 1 || p[2] > n[2] - 1) continue;
            m = fmaxf(m, tri(w, n, p[0], p[1], p[2]));
        }
        out[y * size + x] = m;
    }
}

/* light + glow + ground -> picture. g: [h][w][3] small blurred light, stretched over the frame; back: [H][W][3]; grain: [H][W] */
void develop(const float *img, const float *g, int w, int h, const float *back, const float *grain, int gs, int W, int H,
             float exposure, float bloom, float fade, float grey, float *out) {
#pragma omp parallel for schedule(static)
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
        long p = (long)y * W + x; const float *q = img + 4 * p; float c[3];
        float u = clampf((x + .5f) * w / W - .5f, 0, w - 1.001f), v = clampf((y + .5f) * h / H - .5f, 0, h - 1.001f);
        int i = (int)u, j = (int)v; float a = u - i, b = v - j; const float *G = g + 3 * ((long)j * w + i);
        for (int k = 0; k < 3; k++) {
            float s = (G[k] * (1 - a) + G[k + 3] * a) * (1 - b) + (G[k + 3 * w] * (1 - a) + G[k + 3 * w + 3] * a) * b;
            c[k] = q[k] * exposure + bloom * s + back[3 * p + k] * (0.35f + 0.65f * q[3]);
        }
        float l = 0.8f * (0.3f * c[0] + 0.55f * c[1] + 0.15f * c[2]), n = 0.0045f * grain[(long)y * gs + x];
        for (int k = 0; k < 3; k++) {
            float e = (c[k] + grey * (l - c[k])) * fade;
            e = e * (2.51f * e + 0.03f) / (e * (2.43f * e + 0.59f) + 0.14f);
            out[3 * p + k] = clampf(powf(clampf(e, 0, 1), 1 / 2.2f) + n, 0, 1);
        }
    }
}

/* smooth enlargement of the marched light (Catmull-Rom), 4 channels */
void enlarge(const float *a, int w, int h, int W, int H, float *out) {
#pragma omp parallel for schedule(static)
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
        float u = (x + .5f) * w / W - .5f, v = (y + .5f) * h / H - .5f;
        int i = (int)floorf(u), j = (int)floorf(v); float s = u - i, t = v - j;
        float A[4] = {((-s + 2) * s - 1) * s / 2, ((3 * s - 5) * s * s + 2) / 2, ((-3 * s + 4) * s + 1) * s / 2, (s - 1) * s * s / 2};
        float B[4] = {((-t + 2) * t - 1) * t / 2, ((3 * t - 5) * t * t + 2) / 2, ((-3 * t + 4) * t + 1) * t / 2, (t - 1) * t * t / 2};
        v4 c = {0, 0, 0, 0};
        for (int m = 0; m < 4; m++) { v4 r = {0, 0, 0, 0}; int J = imin(h - 1, imax(0, j + m - 1));
            for (int n = 0; n < 4; n++) { int I = imin(w - 1, imax(0, i + n - 1)); v4 z; memcpy(&z, a + 4 * ((long)J * w + I), 16); r += A[n] * z; }
            c += B[m] * r; }
        for (int k = 0; k < 4; k++) out[4 * ((long)y * W + x) + k] = fmaxf(0, c[k]);
    }
}
