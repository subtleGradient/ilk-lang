/* the C tiers' shared prelude: sizes, the model's layout, the rope table. Included by every C file. */
#ifndef MAYAZ_PRELUDE_H
#define MAYAZ_PRELUDE_H
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdio.h>
#include <fcntl.h>
#include <unistd.h>
#include <sys/mman.h>
#include <sys/stat.h>
#define D 256
#define NV 50368
#define MAXL 1536
#define MAXP 512
#define MAXK 64
typedef struct { float *attn_norm, *wqkv, *wo, *mlp_norm, *wi, *wmo; } layer_w;
typedef struct mayaz_model {
  float *emb, *emb_norm, *final_norm, *head_norm, *head_norm_b;
  layer_w layer[8];                       /* 0..6 encoder, 7 head layer */
  float *proj_q, *norm_q, *norm_q_b, *proj_v, *norm_v, *bil;
  float *pq_bias, *pv_bias;                /* biases broadcast to [256][32] and [256][64]: data, not code */
  float *rope_cos, *rope_sin;              /* [MAXP][32], from the graph's exact fp32 inv_freq */
  float *ws;  size_t ws_floats;            /* the arena: one allocation, reused by every call */
  float *packed; size_t packed_floats;
} mayaz_model;
static const float INV_FREQ[32] = {
  0x1.0000000000000p+0f, 0x1.6014740000000p-1f, 0x1.e4383e0000000p-2f, 0x1.4cfa020000000p-2f,
  0x1.c9f25c0000000p-3f, 0x1.3ae8ea0000000p-3f, 0x1.b119680000000p-4f, 0x1.29d2c60000000p-4f,
  0x1.99999a0000000p-5f, 0x1.19a9f60000000p-5f, 0x1.8360320000000p-6f, 0x1.0a619c0000000p-6f,
  0x1.6e5b7e0000000p-7f, 0x1.f7db100000000p-8f, 0x1.5a7abc0000000p-8f, 0x1.dc846e0000000p-9f,
  0x1.47ae140000000p-9f, 0x1.c2a98a0000000p-10f, 0x1.35e68e0000000p-10f, 0x1.aa35c60000000p-11f,
  0x1.2515fe0000000p-11f, 0x1.9315a60000000p-12f, 0x1.152efc0000000p-12f, 0x1.7d36c00000000p-13f,
  0x1.0624de0000000p-13f, 0x1.6887a00000000p-14f, 0x1.efd74c0000000p-15f, 0x1.54f7d00000000p-15f,
  0x1.d4effe0000000p-16f, 0x1.4277b80000000p-16f, 0x1.bb7e600000000p-17f, 0x1.30f89a0000000p-17f };
#endif
