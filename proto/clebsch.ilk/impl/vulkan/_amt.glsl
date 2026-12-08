// _amt.glsl: the vulkan tier's per-point arithmetic for clebsch.ilk (the c99 tier's _amt.h in GLSL, float32).
// Every kernel addresses one configuration b at a time; arrays are [b][comp][V].

float amt_cell_at(RF32 n, int base, int V, int N, int v, float h, float zeta, float gamma, float form, out float P[9]) {
  const int dx = N * N, dy = N;
  vec3 n0 = vec3(n.v[base + v], n.v[base + V + v], n.v[base + 2 * V + v]);
  vec3 a = (vec3(n.v[base + v + dx], n.v[base + V + v + dx], n.v[base + 2 * V + v + dx]) - n0) / h;
  vec3 b = (vec3(n.v[base + v + dy], n.v[base + V + v + dy], n.v[base + 2 * V + v + dy]) - n0) / h;
  vec3 c = (vec3(n.v[base + v + 1], n.v[base + V + v + 1], n.v[base + 2 * V + v + 1]) - n0) / h;
  const float aa = dot(a, a), bb = dot(b, b), cc = dot(c, c), ab = dot(a, b), bc = dot(b, c), ca = dot(c, a);
  const float s = aa + bb + cc, q = (aa * bb - ab * ab) + (bb * cc - bc * bc) + (cc * aa - ca * ca);
  const float eps = zeta * s, al = 1.0 - eps;
  const float inf = uintBitsToFloat(0x7f800000u);
  float g, dg, kq = 1.0;
  if (form >= 3.5 && form < 4.5) {          // 4 AA: q alone
    g = 0.0; dg = 0.0;
  } else if (form < 0.5 || form >= 2.5) {   // 0 L, 3 SS, 5 det: infinite past cavitation
    if (!(al > 0.0)) { for (int k = 0; k < 9; k++) P[k] = inf; return inf; }
    if (form < 4.5) {
      g = 0.25 * s * (2.0 - eps) * (3.0 / (al * al) - 1.0);
      dg = 0.5 * (3.0 / (al * al * al) - al);
      if (form >= 2.5) kq = 0.0;
    } else {
      g = 0.5 * s * (2.0 - eps) / (al * al);
      dg = 1.0 / (al * al * al);
    }
  } else {               // T00: min(s, 1/zeta), finite past cavitation; form < 1.5 drops q
    g = eps < 1.0 ? s : 1.0 / zeta;
    dg = eps < 1.0 ? 1.0 : 0.0;
    if (form < 1.5) kq = 0.0;
  }
  const float ee = g + kq * q, w2 = 2.0 * (1.0 + 2.0 * gamma * ee);
  const vec3 px = w2 * (dg * a + kq * (a * (bb + cc) - ab * b - ca * c));
  const vec3 py = w2 * (dg * b + kq * (b * (aa + cc) - ab * a - bc * c));
  const vec3 pz = w2 * (dg * c + kq * (c * (aa + bb) - ca * a - bc * b));
  P[0] = px.x; P[1] = px.y; P[2] = px.z; P[3] = py.x; P[4] = py.y; P[5] = py.z; P[6] = pz.x; P[7] = pz.y; P[8] = pz.z;
  return ee + gamma * ee * ee;
}

bool amt_is_cell(int v, int N) { return v / (N * N) < N - 1 && (v / N) % N < N - 1 && v % N < N - 1; }

bool amt_is_edge(int v, int N) {
  const int i = v / (N * N), j = (v / N) % N, k = v % N;
  return i == 0 || j == 0 || k == 0 || i == N - 1 || j == N - 1 || k == N - 1;
}
