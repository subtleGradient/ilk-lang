/* AMX peak probe (M1, Linux userspace). Encodings per corsix/amx. Register-only FMAs, 4 (fp32) or 2 (fp16)
   independent Z accumulators. Prints GFLOP/s for one core. */
#include <stdio.h>
#include <stdint.h>
#include <time.h>
#define AMX_SET() __asm__ volatile("nop\nnop\nnop\n.word (0x201000 + (17 << 5) + 0)" ::: "memory")
#define AMX_CLR() __asm__ volatile("nop\nnop\nnop\n.word (0x201000 + (17 << 5) + 1)" ::: "memory")
#define AMX(op, gpr) __asm__ volatile(".word (0x201000 + (%0 << 5) + 0%1 - ((0%1 >> 4) * 6))" : : "i"(op), "r"((uint64_t)(gpr)) : "memory")
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec * 1e-9; }
int main(void){
  const long N = 50000000;
  AMX_SET();
  uint64_t z0 = 0, z1 = 1ull << 20, z2 = 2ull << 20, z3 = 3ull << 20;
  for (int r = 0; r < 2; r++) {
    double t = now();
    for (long i = 0; i < N; i++) { AMX(12, z0); AMX(12, z1); AMX(12, z2); AMX(12, z3); }
    t = now() - t;
    printf("fma32 16x16 outer: %.0f GFLOP/s (%.2f ns/instr)\n", 4.0 * N * 512 / t / 1e9, t / (4.0 * N) * 1e9);
    t = now();
    for (long i = 0; i < N; i++) { AMX(15, z0); AMX(15, z1); AMX(15, z0); AMX(15, z1); }
    t = now() - t;
    printf("fma16 32x32 outer: %.0f GFLOP/s (%.2f ns/instr)\n", 4.0 * N * 2048 / t / 1e9, t / (4.0 * N) * 1e9);
    t = now();
    for (long i = 0; i < N; i++) { AMX(15, z0 | (1ull<<62)); AMX(15, z1 | (1ull<<62)); AMX(15, z0 | (1ull<<62)); AMX(15, z1 | (1ull<<62)); }
    t = now() - t;
    printf("fma16 32x32 outer, fp32 accum (bit62): %.0f GFLOP/s\n", 4.0 * N * 2048 / t / 1e9);
  }
  AMX_CLR();
  return 0;
}
