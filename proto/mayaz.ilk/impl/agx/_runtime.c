/* the agx tier's runtime (declarations and the rules in _runtime.h). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include "_prelude.h"
#include "_runtime.h"

long ilk_guard_violations = 0;          /* GPU writes outside a checker buffer: read by ilk check */
double agx_last_gpu_us = 0;             /* GPU time of the last submit (timestamps) */
static agx_cmd agx_k;
#define AGX_CK(x) do { VkResult r_ = (x); if (r_) { fprintf(stderr, "agx: %s -> %d\n", #x, r_); abort(); } } while (0)
static agx_ctx *agx_g;
/* agx's kernels assume 32-wide subgroups and fp32 8x8x8 cooperative matrices (gemm.comp); a device without both
   (RADV on a Radeon 780M: 64 wide, 16x16x16 only) is not agx's, and the vulkan tier takes it */
static int agx_suits(VkInstance inst, VkPhysicalDevice pd) {
  VkPhysicalDeviceSubgroupProperties sp = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SUBGROUP_PROPERTIES };
  VkPhysicalDeviceProperties2 p2 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PROPERTIES_2, &sp };
  vkGetPhysicalDeviceProperties2(pd, &p2);
  if (sp.subgroupSize != 32) return 0;
  PFN_vkGetPhysicalDeviceCooperativeMatrixPropertiesKHR get = (PFN_vkGetPhysicalDeviceCooperativeMatrixPropertiesKHR)
    vkGetInstanceProcAddr(inst, "vkGetPhysicalDeviceCooperativeMatrixPropertiesKHR");
  uint32_t n = 0;
  if (!get || get(pd, &n, NULL) || !n) return 0;
  VkCooperativeMatrixPropertiesKHR *cp = calloc(n, sizeof *cp);
  for (uint32_t i = 0; i < n; i++) cp[i].sType = VK_STRUCTURE_TYPE_COOPERATIVE_MATRIX_PROPERTIES_KHR;
  int ok = 0;
  if (get(pd, &n, cp) >= 0)
    for (uint32_t i = 0; i < n && !ok; i++)
      ok = cp[i].MSize == 8 && cp[i].NSize == 8 && cp[i].KSize == 8 && cp[i].scope == VK_SCOPE_SUBGROUP_KHR &&
           cp[i].AType == VK_COMPONENT_TYPE_FLOAT32_KHR && cp[i].BType == VK_COMPONENT_TYPE_FLOAT32_KHR &&
           cp[i].CType == VK_COMPONENT_TYPE_FLOAT32_KHR && cp[i].ResultType == VK_COMPONENT_TYPE_FLOAT32_KHR;
  free(cp);
  return ok;
}
agx_ctx *agx_default(void) {
  if (agx_g) return agx_g;
  agx_ctx *g = calloc(1, sizeof *g);
  VkApplicationInfo app = { VK_STRUCTURE_TYPE_APPLICATION_INFO, .pApplicationName = "mayaz-ilk", .apiVersion = VK_API_VERSION_1_3 };
  VkInstanceCreateInfo ici = { VK_STRUCTURE_TYPE_INSTANCE_CREATE_INFO, .pApplicationInfo = &app };
  if (vkCreateInstance(&ici, NULL, &g->inst)) { free(g); return NULL; }
  uint32_t n = 1; vkEnumeratePhysicalDevices(g->inst, &n, &g->pd);
  if (!n || !agx_suits(g->inst, g->pd)) { vkDestroyInstance(g->inst, NULL); free(g); return NULL; }
  VkPhysicalDeviceProperties pr; vkGetPhysicalDeviceProperties(g->pd, &pr); g->ts_period = pr.limits.timestampPeriod;
  float prio = 1;
  VkDeviceQueueCreateInfo qci = { VK_STRUCTURE_TYPE_DEVICE_QUEUE_CREATE_INFO, .queueFamilyIndex = 0, .queueCount = 1, .pQueuePriorities = &prio };
  VkPhysicalDeviceCooperativeMatrixFeaturesKHR cm = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COOPERATIVE_MATRIX_FEATURES_KHR, .cooperativeMatrix = 1 };
  VkPhysicalDeviceVulkan12Features f12 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VULKAN_1_2_FEATURES, &cm, .bufferDeviceAddress = 1,
                                           .vulkanMemoryModel = 1, .scalarBlockLayout = 1 };
  VkPhysicalDeviceFeatures2 f2 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_FEATURES_2, &f12, .features = { .shaderInt64 = 1 } };
  const char *ext[] = { "VK_KHR_cooperative_matrix" };
  VkDeviceCreateInfo dci = { VK_STRUCTURE_TYPE_DEVICE_CREATE_INFO, &f2, .queueCreateInfoCount = 1, .pQueueCreateInfos = &qci,
                             .enabledExtensionCount = 1, .ppEnabledExtensionNames = ext };
  AGX_CK(vkCreateDevice(g->pd, &dci, NULL, &g->dev));
  vkGetDeviceQueue(g->dev, 0, 0, &g->q);
  VkPhysicalDeviceMemoryProperties mp; vkGetPhysicalDeviceMemoryProperties(g->pd, &mp);
  const VkMemoryPropertyFlags want = VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT | VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT | VK_MEMORY_PROPERTY_HOST_COHERENT_BIT;
  for (g->mt = 0; g->mt < mp.memoryTypeCount && (mp.memoryTypes[g->mt].propertyFlags & want) != want; g->mt++) ;
  VkPushConstantRange pcr = { VK_SHADER_STAGE_COMPUTE_BIT, 0, 256 };
  VkPipelineLayoutCreateInfo pli = { VK_STRUCTURE_TYPE_PIPELINE_LAYOUT_CREATE_INFO, .pushConstantRangeCount = 1, .pPushConstantRanges = &pcr };
  AGX_CK(vkCreatePipelineLayout(g->dev, &pli, NULL, &g->layout));
  VkCommandPoolCreateInfo cpi = { VK_STRUCTURE_TYPE_COMMAND_POOL_CREATE_INFO, .flags = VK_COMMAND_POOL_CREATE_RESET_COMMAND_BUFFER_BIT };
  AGX_CK(vkCreateCommandPool(g->dev, &cpi, NULL, &g->pool));
  VkCommandBufferAllocateInfo cai = { VK_STRUCTURE_TYPE_COMMAND_BUFFER_ALLOCATE_INFO, .commandPool = g->pool, .level = VK_COMMAND_BUFFER_LEVEL_PRIMARY, .commandBufferCount = 1 };
  AGX_CK(vkAllocateCommandBuffers(g->dev, &cai, &g->cb));
  VkFenceCreateInfo fci = { VK_STRUCTURE_TYPE_FENCE_CREATE_INFO };
  AGX_CK(vkCreateFence(g->dev, &fci, NULL, &g->fence));
  VkQueryPoolCreateInfo qpi = { VK_STRUCTURE_TYPE_QUERY_POOL_CREATE_INFO, .queryType = VK_QUERY_TYPE_TIMESTAMP, .queryCount = 2 };
  AGX_CK(vkCreateQueryPool(g->dev, &qpi, NULL, &g->ts));
  agx_k.g = g;
  return agx_g = g;
}
int agx_alloc(agx_ctx *g, agx_buf *b, size_t bytes) {
  memset(b, 0, sizeof *b);
  b->size = bytes ? bytes : 4;
  VkBufferCreateInfo bci = { VK_STRUCTURE_TYPE_BUFFER_CREATE_INFO, .size = b->size,
                             .usage = VK_BUFFER_USAGE_STORAGE_BUFFER_BIT | VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT };
  if (vkCreateBuffer(g->dev, &bci, NULL, &b->buf)) return -1;
  VkMemoryRequirements mr; vkGetBufferMemoryRequirements(g->dev, b->buf, &mr);
  VkMemoryAllocateFlagsInfo maf = { VK_STRUCTURE_TYPE_MEMORY_ALLOCATE_FLAGS_INFO, .flags = VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT };
  VkMemoryAllocateInfo mai = { VK_STRUCTURE_TYPE_MEMORY_ALLOCATE_INFO, &maf, mr.size, g->mt };
  if (vkAllocateMemory(g->dev, &mai, NULL, &b->mem)) return -1;
  vkBindBufferMemory(g->dev, b->buf, b->mem, 0);
  if (vkMapMemory(g->dev, b->mem, 0, VK_WHOLE_SIZE, 0, (void **)&b->host)) return -1;
  VkBufferDeviceAddressInfo bai = { VK_STRUCTURE_TYPE_BUFFER_DEVICE_ADDRESS_INFO, .buffer = b->buf };
  b->addr = vkGetBufferDeviceAddress(g->dev, &bai);
  return 0;
}
void agx_release(agx_ctx *g, agx_buf *b) { if (b->buf) { vkDestroyBuffer(g->dev, b->buf, NULL); vkFreeMemory(g->dev, b->mem, NULL); } memset(b, 0, sizeof *b); }
void agx_tmp_in(agx_ctx *g, agx_tmp *t, const void *src, size_t bytes, int copy) {
  memset(t, 0, sizeof *t);
  if (!src) return;
  if (agx_alloc(g, &t->b, bytes + 2 * AGX_GUARD)) abort();
  t->owned = 1; t->bytes = bytes; t->addr = t->b.addr + AGX_GUARD;
  memset(t->b.host, 0xFF, AGX_GUARD); memset(t->b.host + AGX_GUARD + bytes, 0xFF, AGX_GUARD);
  if (copy) memcpy(t->b.host + AGX_GUARD, src, bytes); else memset(t->b.host + AGX_GUARD, 0xFF, bytes);
}
void agx_tmp_out(agx_tmp *t, void *dst) { if (t->owned && dst) memcpy(dst, t->b.host + AGX_GUARD, t->bytes); }
void agx_tmp_free(agx_ctx *g, agx_tmp *t) {
  if (!t->owned) return;
  for (size_t i = 0; i < AGX_GUARD; i++)
    if (t->b.host[i] != 0xFF || t->b.host[AGX_GUARD + t->bytes + i] != 0xFF) { ilk_guard_violations++; break; }
  agx_release(g, &t->b); t->owned = 0;
}
agx_cmd *agx_begin(agx_ctx *g) {
  VkCommandBufferBeginInfo bi = { VK_STRUCTURE_TYPE_COMMAND_BUFFER_BEGIN_INFO, .flags = VK_COMMAND_BUFFER_USAGE_ONE_TIME_SUBMIT_BIT };
  AGX_CK(vkBeginCommandBuffer(g->cb, &bi));
  vkCmdResetQueryPool(g->cb, g->ts, 0, 2);
  vkCmdWriteTimestamp(g->cb, VK_PIPELINE_STAGE_TOP_OF_PIPE_BIT, g->ts, 0);
  g->bound = -1;
  return &agx_k;
}
static VkPipeline agx_pipe(agx_ctx *g, int i) {
  if (!g->pipe[i]) {
    VkShaderModuleCreateInfo smi = { VK_STRUCTURE_TYPE_SHADER_MODULE_CREATE_INFO, .codeSize = ilk_agx_spv_bytes[i], .pCode = ilk_agx_spv[i] };
    VkShaderModule sm; AGX_CK(vkCreateShaderModule(g->dev, &smi, NULL, &sm));
    VkComputePipelineCreateInfo cpi = { VK_STRUCTURE_TYPE_COMPUTE_PIPELINE_CREATE_INFO,
      .stage = { VK_STRUCTURE_TYPE_PIPELINE_SHADER_STAGE_CREATE_INFO, .stage = VK_SHADER_STAGE_COMPUTE_BIT, .module = sm, .pName = "main" },
      .layout = g->layout };
    AGX_CK(vkCreateComputePipelines(g->dev, VK_NULL_HANDLE, 1, &cpi, NULL, &g->pipe[i]));
    vkDestroyShaderModule(g->dev, sm, NULL);
  }
  return g->pipe[i];
}
void agx_dispatch(agx_cmd *k, int pipe, const void *pc, uint32_t size, uint32_t gx, uint32_t gy, uint32_t gz) {
  agx_ctx *g = k->g;
  if (!gx || !gy || !gz) return;
  if (g->bound != pipe) { vkCmdBindPipeline(g->cb, VK_PIPELINE_BIND_POINT_COMPUTE, agx_pipe(g, pipe)); g->bound = pipe; }
  vkCmdPushConstants(g->cb, g->layout, VK_SHADER_STAGE_COMPUTE_BIT, 0, size, pc);
  vkCmdDispatch(g->cb, gx, gy, gz);
}
void agx_barrier(agx_cmd *k) {
  VkMemoryBarrier mb = { VK_STRUCTURE_TYPE_MEMORY_BARRIER, .srcAccessMask = VK_ACCESS_SHADER_WRITE_BIT,
                         .dstAccessMask = VK_ACCESS_SHADER_READ_BIT | VK_ACCESS_SHADER_WRITE_BIT };
  vkCmdPipelineBarrier(k->g->cb, VK_PIPELINE_STAGE_COMPUTE_SHADER_BIT, VK_PIPELINE_STAGE_COMPUTE_SHADER_BIT, 0, 1, &mb, 0, NULL, 0, NULL);
}
void agx_submit_wait(agx_cmd *k) {
  agx_ctx *g = k->g;
  VkMemoryBarrier mb = { VK_STRUCTURE_TYPE_MEMORY_BARRIER, .srcAccessMask = VK_ACCESS_SHADER_WRITE_BIT, .dstAccessMask = VK_ACCESS_HOST_READ_BIT };
  vkCmdPipelineBarrier(g->cb, VK_PIPELINE_STAGE_COMPUTE_SHADER_BIT, VK_PIPELINE_STAGE_HOST_BIT, 0, 1, &mb, 0, NULL, 0, NULL);
  vkCmdWriteTimestamp(g->cb, VK_PIPELINE_STAGE_BOTTOM_OF_PIPE_BIT, g->ts, 1);
  AGX_CK(vkEndCommandBuffer(g->cb));
  VkSubmitInfo si = { VK_STRUCTURE_TYPE_SUBMIT_INFO, .commandBufferCount = 1, .pCommandBuffers = &g->cb };
  AGX_CK(vkQueueSubmit(g->q, 1, &si, g->fence));
  AGX_CK(vkWaitForFences(g->dev, 1, &g->fence, VK_TRUE, UINT64_MAX));
  AGX_CK(vkResetFences(g->dev, 1, &g->fence));
  uint64_t t[2];
  if (!vkGetQueryPoolResults(g->dev, g->ts, 0, 2, sizeof t, t, 8, VK_QUERY_RESULT_64_BIT | VK_QUERY_RESULT_WAIT_BIT))
    agx_last_gpu_us = (t[1] - t[0]) * g->ts_period / 1000.0;
}
mayaz_gpu *mayaz_gpu_open(mayaz_model *m) {
  mayaz_gpu *G = calloc(1, sizeof *G);
  if (!(G->g = agx_default())) { free(G); return NULL; }
  G->host_w = m->packed;
  const long Lp = MAXL;
  G->a_floats = 256 * Lp * 4 + 512 * Lp + Lp * 256 + 768 * Lp + 384 * Lp + 6 * Lp * Lp + 64 * Lp + 4 * Lp
                + 512 * 32 + 512 * 64 + 256 * 32 * 3 + 256 * 64 * 2 + 4096 + 3 * AGX_IO;
  if (agx_alloc(G->g, &G->w, m->packed_floats * 4) || agx_alloc(G->g, &G->a, G->a_floats * 4)) return NULL;
  memcpy(G->w.host, m->packed, m->packed_floats * 4);
  memset(G->a.host, 0, G->a_floats * 4);
  return G;
}
void mayaz_gpu_close(mayaz_gpu *G) { if (G) { agx_release(G->g, &G->w); agx_release(G->g, &G->a); free(G); } }
void mayaz_gpu_poison(mayaz_gpu *G) { float *a = (float *)G->a.host; for (size_t i = 0; i < G->a_floats; i++) a[i] = NAN; }
