#ifndef ILK_VULKAN_PRELUDE
#define ILK_VULKAN_PRELUDE
// GLSL helpers for the vulkan tier: agx's, unchanged (the same Cephes exp and Numerical Recipes erfc as the CPU macros).
float exp_neg(float x) {
  x = max(x, -87.33654);
  float n = floor(x * 1.44269504088896341 + 0.5);
  float r = x - n * 0.693359375;
  r = r - n * -2.12194440e-4;
  float p = 1.9875691500e-4;
  p = p * r + 1.3981999507e-3;
  p = p * r + 8.3334519073e-3;
  p = p * r + 4.1665795894e-2;
  p = p * r + 1.6666665459e-1;
  p = p * r + 5.0000001201e-1;
  return (p * r * r + r + 1.0) * uintBitsToFloat(uint(int(n) + 127) << 23);
}
float gelu_erfc(float a) {
  float z = abs(a) * 0.70710678118654752;
  float t = 1.0 / (1.0 + 0.5 * z);
  float p = 0.17087277;
  p = p * t - 0.82215223; p = p * t + 1.48851587; p = p * t - 1.13520398; p = p * t + 0.27886807;
  p = p * t - 0.18628806; p = p * t + 0.09678418; p = p * t + 0.37409196; p = p * t + 1.00002368;
  p = p * t - 1.26551223;
  float e = t * exp_neg(p - z * z);
  return (0.5 * a) * (a < 0.0 ? e : 2.0 - e);
}
#endif
