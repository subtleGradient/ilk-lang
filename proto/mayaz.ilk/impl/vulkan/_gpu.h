/* mayaz.ilk's GPU handle on the vulkan tier: the weights and an arena on the device, made by mayaz_gpu_open from a
   model handle. The device itself (and the rules for it) is common.ilk's runtime, _runtime.h. */
#ifndef MAYAZ_VULKAN_GPU_H
#define MAYAZ_VULKAN_GPU_H
#include "_prelude.h"
#include "_runtime.h"

/* the model on the GPU: the packed weights copied once into device memory, a device arena, and host staging for
   each decision's inputs and logits */
typedef struct mayaz_gpu { vulkan_ctx *g; vulkan_cmd *k; vulkan_buf w, a, io; const float *host_w; size_t a_floats; } mayaz_gpu;
#define VULKAN_IO 8192                    /* floats at the arena's end (and in io): ids, pos, seg, os, oe, z */
mayaz_gpu *mayaz_gpu_open(mayaz_model *m);
void mayaz_gpu_close(mayaz_gpu *G);
void mayaz_gpu_poison(mayaz_gpu *G);
#endif
