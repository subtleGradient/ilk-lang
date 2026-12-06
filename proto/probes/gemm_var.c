/* time gemm variants (SPIR-V files) at one shape, same push constants as the agx gemm cell */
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
int main(int argc, char **argv) {
  agx_ctx *g = agx_default(); agx_buf c, p, q; agx_alloc(g, &c, 64 << 20); agx_alloc(g, &p, 64 << 20); agx_alloc(g, &q, 64 << 20);
  int I = 576, J = 768, K = 256, reps = 20;
  struct { uint64_t C, Z0, P, Q; int32_t I, J, K, ldc, ldz, ldp, ldq, pb, qb, has_Z0; } pc =
    { c.addr, 0, p.addr, q.addr, I, J, K, I, I, I, 32, 32, K * 32, 0 };
  for (int a = 1; a < argc; a++) {
    VkPipeline pl = mk(g, argv[a]);
    agx_cmd *k = agx_begin(g);
    vkCmdBindPipeline(g->cb, VK_PIPELINE_BIND_POINT_COMPUTE, pl);
    vkCmdPushConstants(g->cb, g->layout, VK_SHADER_STAGE_COMPUTE_BIT, 0, sizeof pc, &pc);
    for (int r = 0; r < reps; r++) vkCmdDispatch(g->cb, (I + 63) / 64, (J + 63) / 64, 1);   /* back to back, no barriers */
    double t = now(); agx_submit_wait(k); t = now() - t;
    printf("%-16s %d x 576x768x256: %7.0f µs -> %.2f TFLOP/s\n", argv[a], reps, t, 2.0 * I * J * K * reps / t / 1e6);
  }
  return 0;
}
