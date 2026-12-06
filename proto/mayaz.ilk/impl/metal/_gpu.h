/* mayaz.ilk's GPU handle on the metal tier: the weights and an arena on the device, made by mayaz_gpu_open from a
   model handle. The device itself (and the rules for it) is common.ilk's runtime, _runtime.h. */
#ifndef MAYAZ_METAL_GPU_H
#define MAYAZ_METAL_GPU_H
#include "_prelude.h"
#include "_runtime.h"

/* the model on the GPU: the packed weights copied once into shared memory, and a GPU arena */
typedef struct mayaz_gpu { metal_ctx *g; metal_buf w, a; const float *host_w; size_t a_floats; } mayaz_gpu;
#define METAL_IO 8192                     /* floats at the arena's end: ids, pos, seg, os, oe, z */
mayaz_gpu *mayaz_gpu_open(mayaz_model *m);
void mayaz_gpu_close(mayaz_gpu *G);
void mayaz_gpu_poison(mayaz_gpu *G);
#endif
