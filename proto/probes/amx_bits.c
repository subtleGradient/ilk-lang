/* Pin down AMX operand semantics on this M1 (corsix/amx encodings), by experiment. */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#define AMX_SET() __asm__ volatile("nop\nnop\nnop\n.word (0x201000 + (17 << 5) + 0)" ::: "memory")
#define AMX_CLR() __asm__ volatile("nop\nnop\nnop\n.word (0x201000 + (17 << 5) + 1)" ::: "memory")
#define AMX(op, gpr) __asm__ volatile(".word (0x201000 + (%0 << 5) + 0%1 - ((0%1 >> 4) * 6))" : : "i"(op), "r"((uint64_t)(gpr)) : "memory")
enum { LDX=0, LDY=1, STX=2, STY=3, LDZ=4, STZ=5, FMA32=12, FMA16=15 };
static float zbuf[64][16] __attribute__((aligned(128)));
static void dumpz(void){ for (int r = 0; r < 64; r++) AMX(STZ, (uint64_t)zbuf[r] | ((uint64_t)r << 56)); }
static void zeroz(void){ static float zero[16] __attribute__((aligned(128))); for (int r = 0; r < 64; r++) AMX(LDZ, (uint64_t)zero | ((uint64_t)r << 56)); }
int main(void){
  static float a[32] __attribute__((aligned(128))), b[32] __attribute__((aligned(128))), o[32] __attribute__((aligned(128)));
  for (int i = 0; i < 32; i++) { a[i] = i; b[i] = 100 + i; }
  setvbuf(stdout, NULL, _IONBF, 0);
  AMX_SET();
  /* 1. pair load (bit 62) into x2,x3 then store each */
  AMX(LDX, (uint64_t)a | (2ull << 56) | (1ull << 62));
  memset(o, 0, sizeof o); AMX(STX, (uint64_t)o | (2ull << 56)); AMX(STX, (uint64_t)(o + 16) | (3ull << 56));
  printf("pair ldx: x2[0]=%g x2[15]=%g x3[0]=%g x3[15]=%g (expect 0 15 16 31)\n", o[0], o[15], o[16], o[31]);
  /* 2. fma32 tile mapping: x = a[0..15] at xoff 0 (x0), y = b at yoff 0 (y0) */
  AMX(LDX, (uint64_t)a | (0ull << 56)); AMX(LDY, (uint64_t)b | (0ull << 56));
  for (int t = 0; t < 4; t++) {
    zeroz();
    AMX(FMA32, ((uint64_t)t << 20));
    dumpz();
    int nz = -1, cnt = 0; for (int r = 0; r < 64; r++) for (int c = 0; c < 16; c++) if (zbuf[r][c] != 0) { if (nz < 0) nz = r; cnt++; }
    printf("fma32 zrow=%d: first nonzero row %d, nonzero count %d, z[%d][3]=%g (x[3]*y[0]=%g), z[%d+4][3]=%g (x[3]*y[1]=%g)\n",
           t, nz, cnt, nz, zbuf[nz][3], a[3]*b[0], nz, zbuf[nz+4][3], a[3]*b[1]);
  }
  /* 3. x/y byte offsets: xoff=64 selects x1 */
  AMX(LDX, (uint64_t)(a + 16) | (1ull << 56));
  zeroz(); AMX(FMA32, (64ull << 10)); dumpz();
  printf("xoff=64: z[0][0]=%g (expect x1[0]*y0[0]=%g)\n", zbuf[0][0], a[16]*b[0]);
  AMX(LDY, (uint64_t)(b + 16) | (1ull << 56));
  zeroz(); AMX(FMA32, 64ull); dumpz();
  printf("yoff=64: z[0][0]=%g (expect x0[0]*y1[0]=%g)\n", zbuf[0][0], a[0]*b[16]);
  /* 4. bit 27: skip Z input (z = x*y) */
  zeroz(); AMX(FMA32, 0); AMX(FMA32, 0); dumpz(); float acc = zbuf[0][1];
  AMX(FMA32, (1ull << 27)); dumpz();
  printf("accumulate twice z[0][1]=%g; then bit27 -> z[0][1]=%g (expect %g then %g)\n", acc, zbuf[0][1], 2*a[1]*b[0], a[1]*b[0]);
  /* 5. ldz pair (bit 62) */
  static float zz[2][16] __attribute__((aligned(128))); for (int i = 0; i < 32; i++) ((float*)zz)[i] = -i;
  AMX(LDZ, (uint64_t)zz | (10ull << 56) | (1ull << 62)); dumpz();
  printf("ldz pair at row 10: z[10][1]=%g z[11][1]=%g (expect -1 -17)\n", zbuf[10][1], zbuf[11][1]);
  /* 6. unaligned (64-byte) pair load */
  static float big[64] __attribute__((aligned(128))); for (int i = 0; i < 64; i++) big[i] = i;
  AMX(LDX, (uint64_t)(big + 16) | (4ull << 56) | (1ull << 62));
  AMX(STX, (uint64_t)o | (4ull << 56)); AMX(STX, (uint64_t)(o + 16) | (5ull << 56));
  printf("pair ldx from 64B-aligned addr: x4[0]=%g x5[0]=%g (expect 16 32)\n", o[0], o[16]);
  AMX_CLR();
  return 0;
}
