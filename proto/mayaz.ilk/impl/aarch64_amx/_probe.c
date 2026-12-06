/* The aarch64_amx tier's feature probe: does this CPU run Apple's AMX from user space, with the semantics the gemm
 * cell relies on? ilk builds this file alone into a program and runs it in a child process; exit 0 puts the tier in
 * this host's CPU chain. Anything else, including SIGILL on a CPU without AMX (or a kernel that does not enable it),
 * leaves the tier out, and the build falls back to the next tier (aarch64, then c99).
 * It runs the instructions gemm uses (SET, LDZ, LDX, LDY, FMA32, STZ, CLR) on one 16-wide row and checks the row:
 * z[0][i] = 0 + x[i] * y[0]. Encodings as in _amx.inc (corsix/amx). Not a cell: it is never linked into a library. */
#include <stdint.h>
#include <stdio.h>

#if defined(__aarch64__) || defined(__arm64__)
#define AMX_OP(op, val) __asm__ volatile("mov x0, %0\n\t.inst (0x00201000 + (" #op " << 5) + 0)" \
                                         : : "r"((uint64_t)(val)) : "x0", "memory")
#define AMX_CTL(n) __asm__ volatile("nop\n\tnop\n\tnop\n\t.inst (0x00201000 + (17 << 5) + " #n ")" : : : "memory")

int main(void) {
    static float x[16] __attribute__((aligned(128))), y[16] __attribute__((aligned(128))),
        z0[16] __attribute__((aligned(128))), out[16] __attribute__((aligned(128)));
    for (int i = 0; i < 16; i++) { x[i] = (float)(i + 1); y[i] = 0.5f * (float)(i + 3); z0[i] = 0.0f; out[i] = -1.0f; }
    AMX_CTL(0);                                    /* AMX_SET */
    AMX_OP(4, (uint64_t)(uintptr_t)z0);           /* LDZ row 0 */
    AMX_OP(0, (uint64_t)(uintptr_t)x);            /* LDX register 0 */
    AMX_OP(1, (uint64_t)(uintptr_t)y);            /* LDY register 0 */
    AMX_OP(12, 0);                                 /* FMA32: z[4j][i] += x[i] * y[j] */
    AMX_OP(5, (uint64_t)(uintptr_t)out);          /* STZ row 0 */
    AMX_CTL(1);                                    /* AMX_CLR */
    for (int i = 0; i < 16; i++)
        if (out[i] != x[i] * y[0]) {
            fprintf(stderr, "amx probe: z[0][%d] = %g, want %g\n", i, out[i], x[i] * y[0]);
            return 1;
        }
    return 0;
}
#else
int main(void) { return 1; }                       /* not AArch64: no AMX */
#endif
