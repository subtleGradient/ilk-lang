/* dllm.ilk's public C API (stable; UNRATIFIED 2026-12-06). Consumers (demo/, bin/dllm, bindings) include this
   file, link libdllm, and never call ilk_* columns directly: these calls stay the same while columns evolve.

   Threading: one call at a time per handle; separate handles share nothing (each holds its weights, arena and
   workers). dllm_open_threads(path, n) with n > 1 starts n - 1 worker threads that share each denoise and
   generate step; the results have the same bits as n = 1. n ≤ 0 is auto, the fastest count measured: the physical
   cores of the fastest class (M1: its 4 performance cores; i7-7700K: 4 cores, not 8 hyperthreads). dllm_open is
   auto: the intent holder, 2026-12-06: "should default to max threads to be fast by default". n = 1 starts no
   thread. Idle workers sleep between calls and spin during one. The library reads no environment variable:
   runners and bindings pass auto, or $DLLM_THREADS.
   Allocation: dllm_open allocates everything (weights packed into panels, ~1.8 GB for Qwen3-0.6B, plus the
   embedding mapped read-only from the file, plus an arena sized for rows up to DLLM_MAX_LEN tokens and the thread
   count). No other call allocates or starts a thread. With n = 1 no call makes a syscall; with n > 1 denoise's only
   syscalls wake and park its workers. dllm_info(m, "threads") is the count the handle uses. */
#ifndef DLLM_H
#define DLLM_H
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif

#define DLLM_MAX_LEN 1024                 /* the longest row (prompt + generated tokens) a handle accepts */

typedef struct dllm_model dllm_model;

/* weights_f32: the packed fp32 weights (proto/dllm/ref/spec.py --export); its index weights.toml must sit beside
   it (same name, .toml). NULL on failure (missing file, index mismatch, out of memory). */
dllm_model *dllm_open(const char *weights_f32);
/* the same, with `threads` threads per step (the caller included; ≤ 0 is auto, as dllm_open; at most 16) */
dllm_model *dllm_open_threads(const char *weights_f32, int threads);
void dllm_close(dllm_model *m);
/* evidence hook: fill the arena with NaN, so a call that reads a value it did not write cannot pass */
void dllm_poison(dllm_model *m);

/* the model's sizes and special ids, by name: "d" "layers" "heads" "kv_heads" "head_dim" "ff" "vocab" "mask_id"
   "eos_id" "pad_id" "max_len" "threads". -1 for an unknown key. */
long dllm_info(const dllm_model *m, const char *key);

/* One denoising step over ids[0..L) (masks are dllm_info(m, "mask_id")). For each position p in [lo, hi):
   top[p - lo] and conf[p - lo] are the most likely token and its softmax probability when p is masked, and -1 and
   -1 when it is not. Returns the number of masked positions in [lo, hi), or < 0 on bad arguments. */
long dllm_denoise(dllm_model *m, const int32_t *ids, long L, long lo, long hi, int32_t *top, float *conf);

/* Called after each step with the canvas; return nonzero to stop early (the canvas keeps what was committed). */
typedef int (*dllm_step_fn)(void *ctx, const int32_t *x, long L, long step, long steps);

/* The README sampler (batch 1, low-confidence remasking). x[0..P) is the prompt; x[P..P+max_new) is overwritten
   with masks, then filled. max_new must be a multiple of block, and steps a multiple of max_new / block.
   temperature must be 0 for now (> 0 returns -5: the Gumbel sampler is not a column yet; seed is reserved for it).
   at (optional, P + max_new entries) gets the step that committed each position (-1 for the prompt).
   on_step (optional) is called after every step. Returns 0, or < 0 on bad arguments. */
long dllm_generate(dllm_model *m, int32_t *x, long P, long max_new, long steps, long block, double temperature,
                   uint64_t seed, int32_t *at, dllm_step_fn on_step, void *ctx);

#ifdef __cplusplus
}
#endif
#endif
