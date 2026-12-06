/* GPU arithmetic peak under the Asahi driver: scalar FMA chains, and cooperative 8x8x8 fp32 multiply-adds.
   Wall clock (the driver's timestamps read 0), long kernels so submit latency is noise. */
#include <vulkan/vulkan.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <time.h>
typedef struct { VkInstance inst; VkPhysicalDevice pd; VkDevice dev; VkQueue q; uint32_t mt; VkPipelineLayout layout; VkPipeline pipe[64];
  VkCommandPool pool; VkCommandBuffer cb; VkFence fence; VkQueryPool ts; float ts_period; int bound; } agx_ctx;
typedef struct { agx_ctx *g; } agx_cmd;
typedef struct { VkBuffer buf; VkDeviceMemory mem; unsigned char *host; uint64_t addr; size_t size; } agx_buf;
agx_ctx *agx_default(void); agx_cmd *agx_begin(agx_ctx *g); void agx_submit_wait(agx_cmd *k);
int agx_alloc(agx_ctx *g, agx_buf *b, size_t bytes);
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e6 + t.tv_nsec / 1e3; }
static VkPipeline mk(agx_ctx *g, const char *path) {
  FILE *f = fopen(path, "rb"); fseek(f, 0, SEEK_END); long sz = ftell(f); rewind(f);
  uint32_t *code = malloc(sz); if (fread(code, 1, sz, f) != (size_t)sz) exit(1); fclose(f);
  VkShaderModuleCreateInfo smi = { VK_STRUCTURE_TYPE_SHADER_MODULE_CREATE_INFO, .codeSize = sz, .pCode = code };
  VkShaderModule sm; vkCreateShaderModule(g->dev, &smi, NULL, &sm);
  VkComputePipelineCreateInfo cpi = { VK_STRUCTURE_TYPE_COMPUTE_PIPELINE_CREATE_INFO,
    .stage = { VK_STRUCTURE_TYPE_PIPELINE_SHADER_STAGE_CREATE_INFO, .stage = VK_SHADER_STAGE_COMPUTE_BIT, .module = sm, .pName = "main" }, .layout = g->layout };
  VkPipeline p; vkCreateComputePipelines(g->dev, VK_NULL_HANDLE, 1, &cpi, NULL, &p); return p;
}
int main(void) {
  agx_ctx *g = agx_default(); agx_buf a; agx_alloc(g, &a, 64 << 20);
  struct { uint64_t a; int32_t n, k; } pc = { a.addr, 0, 0 };
  VkPipeline pf = mk(g, "fma_peak.spv"), pm = mk(g, "mma_peak.spv");
  for (int which = 0; which < 2; which++) {
    for (int n = 1024; n <= 16384; n *= 4) {
      const uint32_t groups = which ? 1024 : 1024;     /* fma: 256 threads x 8 chains; mma: 4 subgroups x 4 chains */
      pc.n = n;
      double best = 1e30;
      for (int r = 0; r < 3; r++) {
        agx_cmd *k = agx_begin(g);
        vkCmdBindPipeline(g->cb, VK_PIPELINE_BIND_POINT_COMPUTE, which ? pm : pf);
        vkCmdPushConstants(g->cb, g->layout, VK_SHADER_STAGE_COMPUTE_BIT, 0, sizeof pc, &pc);
        vkCmdDispatch(g->cb, groups, 1, 1);
        double t = now(); agx_submit_wait(k); t = now() - t; if (t < best) best = t;
      }
      double flop = which ? (double)groups * 4 /*subgroups*/ * 4 /*chains*/ * n * 8 * 8 * 8 * 2
                          : (double)groups * 256 * 8 * n * 2;
      printf("%s n=%5d: %8.0f µs  %.2f TFLOP/s\n", which ? "coopmat 8x8x8 f32" : "scalar fma f32   ", n, best, flop / best / 1e6);
    }
  }
  return 0;
}
