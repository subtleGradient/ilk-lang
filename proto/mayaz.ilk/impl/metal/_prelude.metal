// the metal tier's shared helpers: exp and erfc by the same methods as the t8103 macros and the agx helpers
// (Cephes exp; Numerical Recipes erfcc, relative error < 1.2e-7). Included by every kernel; the guard makes it once.
#ifndef ILK_METAL_PRELUDE
#define ILK_METAL_PRELUDE
#include <metal_stdlib>
using namespace metal;

static inline float exp_neg(float x) {
  x = max(x, -87.33654f);
  const float n = floor(x * 1.44269504088896341f + 0.5f);
  float r = x - n * 0.693359375f;
  r = r - n * -2.12194440e-4f;
  float p = 1.9875691500e-4f;
  p = p * r + 1.3981999507e-3f;
  p = p * r + 8.3334519073e-3f;
  p = p * r + 4.1665795894e-2f;
  p = p * r + 1.6666665459e-1f;
  p = p * r + 5.0000001201e-1f;
  return (p * r * r + r + 1.0f) * as_type<float>(uint(int(n) + 127) << 23);
}

static inline float gelu_erfc(float a) {
  const float z = abs(a) * 0.70710678118654752f;
  const float t = 1.0f / (1.0f + 0.5f * z);
  float p = 0.17087277f;
  p = p * t - 0.82215223f; p = p * t + 1.48851587f; p = p * t - 1.13520398f; p = p * t + 0.27886807f;
  p = p * t - 0.18628806f; p = p * t + 0.09678418f; p = p * t + 0.37409196f; p = p * t + 1.00002368f;
  p = p * t - 1.26551223f;
  const float e = t * exp_neg(p - z * z);
  return (0.5f * a) * (a < 0.0f ? e : 2.0f - e);
}
#endif
