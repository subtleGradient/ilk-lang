/* gemm: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk.

   Each output still sums Z0 (or 0) + q·p over k = 0, 1, … in order, one rounding per product and per sum, so the
   result is the plain triple loop's, bit for bit. The loops are only arranged so each value is loaded fewer times:
   - a tile of TJ × TI outputs is summed in locals, so every p feeds TJ outputs and every q feeds TI;
   - TI and TJ divide 32, so a tile never straddles a 32-wide block of P or Q, and its p's sit side by side;
   - columns i are taken CI at a time, so that slice of P is reused from cache by every tile of a pass over Q. */
#include "_prelude.h"
#include "ilk.h"

enum { TI = 16, TJ = 4, CI = 128 };

static void tile_full(float *C, const float *Z0, const float *p, const float *q, long K, long ldc, long ldz,
                      long ldp, long ldq)
{
  float acc[TJ][TI];
#pragma GCC unroll 4
  for (int u = 0; u < TJ; u++)
#pragma GCC unroll 16
    for (int t = 0; t < TI; t++) acc[u][t] = Z0 ? Z0[u * ldz + t] : 0.0f;
  for (long k = 0; k < K; k++) {
    const float *pk = p + k * ldp, *qk = q + k * ldq;
#pragma GCC unroll 4
    for (int u = 0; u < TJ; u++)
#pragma GCC unroll 16
      for (int t = 0; t < TI; t++) acc[u][t] += qk[u] * pk[t];
  }
#pragma GCC unroll 4
  for (int u = 0; u < TJ; u++)
#pragma GCC unroll 16
    for (int t = 0; t < TI; t++) C[u * ldc + t] = acc[u][t];
}

static void tile_edge(float *C, const float *Z0, const float *p, const float *q, long K, long ldc, long ldz,
                      long ldp, long ldq, long ni, long nj)
{
  float acc[TJ][TI];
  for (long u = 0; u < nj; u++)
    for (long t = 0; t < ni; t++) acc[u][t] = Z0 ? Z0[u * ldz + t] : 0.0f;
  for (long k = 0; k < K; k++) {
    const float *pk = p + k * ldp, *qk = q + k * ldq;
    for (long u = 0; u < nj; u++)
      for (long t = 0; t < ni; t++) acc[u][t] += qk[u] * pk[t];
  }
  for (long u = 0; u < nj; u++)
    for (long t = 0; t < ni; t++) C[u * ldc + t] = acc[u][t];
}

void ilk_gemm__c99(float *C, const float *Z0, const float *P, const float *Q, long I, long J, long K, long ldc,
                   long ldz, long ldp, long ldq, long pb, long qb)
{
  for (long i1 = 0; i1 < I; i1 += CI) {
    const long i2 = i1 + CI < I ? i1 + CI : I;
    for (long j = 0; j < J; j += TJ) {
      const long nj = J - j < TJ ? J - j : TJ;
      const float *q = Q + (j / 32) * qb + j % 32;
      for (long i = i1; i < i2; i += TI) {
        const long ni = i2 - i < TI ? i2 - i : TI;
        const float *p = P + (i / 32) * pb + i % 32, *z = Z0 ? Z0 + j * ldz + i : NULL;
        if (ni == TI && nj == TJ) tile_full(C + j * ldc + i, z, p, q, K, ldc, ldz, ldp, ldq);
        else tile_edge(C + j * ldc + i, z, p, q, K, ldc, ldz, ldp, ldq, ni, nj);
      }
    }
  }
}
