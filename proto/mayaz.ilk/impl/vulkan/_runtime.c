/* the vulkan tier's runtime (declarations and the rules in _runtime.h). */
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "_prelude.h"
#include "_runtime.h"

long ilk_guard_violations = 0;          /* GPU writes outside a checker buffer: read by ilk check */

#define VULKAN_PENDING 16
struct vulkan_ctx {
  VkInstance inst; VkPhysicalDevice pd; VkDevice dev; VkQueue q; uint32_t qf;
  VkPhysicalDeviceMemoryProperties mp;
  VkPipelineLayout layout; VkPipeline pipe[64];
  pthread_mutex_t lock;                 /* pipelines made on first use, and the queue (submissions) */
  vulkan_cmd *k0;                       /* the checker's command */
  char name[VK_MAX_PHYSICAL_DEVICE_NAME_SIZE];
};
struct vulkan_cmd {
  vulkan_ctx *g; VkCommandPool pool; VkCommandBuffer cb; VkFence fence; int bound, recording, failed;
  int n; struct { VkBuffer dev, stage; size_t bytes; } tx[VULKAN_PENDING];   /* checker buffers: up, then back */
};

/* memory: device-local for what kernels touch (not the small host-visible window of a discrete GPU, when there is
   a choice); host-coherent for staging, cached if the device offers it (reading results back) */
static int mem_type(vulkan_ctx *g, uint32_t bits, int where) {
  int best = -1, score = 0;
  for (uint32_t i = 0; i < g->mp.memoryTypeCount; i++) {
    if (!(bits & (1u << i))) continue;
    const VkMemoryPropertyFlags f = g->mp.memoryTypes[i].propertyFlags;
    int s;
    if (where == VULKAN_DEVICE) {
      if (!(f & VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT)) continue;
      s = (f & VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT) ? 1 : 2;
    } else {
      const VkMemoryPropertyFlags need = VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT | VK_MEMORY_PROPERTY_HOST_COHERENT_BIT;
      if ((f & need) != need) continue;
      s = 1 + ((f & VK_MEMORY_PROPERTY_HOST_CACHED_BIT) ? 2 : 0) + ((f & VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT) ? 0 : 1);
    }
    if (s > score) { best = (int)i; score = s; }
  }
  return best;
}

static vulkan_ctx *vk_make(void) {
  vulkan_ctx *g = calloc(1, sizeof *g);
  if (!g) return NULL;
  VkApplicationInfo app = { VK_STRUCTURE_TYPE_APPLICATION_INFO, .pApplicationName = "mayaz-ilk", .apiVersion = VK_API_VERSION_1_2 };
  VkInstanceCreateInfo ici = { VK_STRUCTURE_TYPE_INSTANCE_CREATE_INFO, .pApplicationInfo = &app };
  if (vkCreateInstance(&ici, NULL, &g->inst)) { free(g); return NULL; }
  VkPhysicalDevice pds[16];
  uint32_t n = 16;
  if (vkEnumeratePhysicalDevices(g->inst, &n, pds) < 0) n = 0;
  int best = -1, rank = 0;
  uint32_t qf = 0;
  VkPhysicalDeviceVulkan12Features have12 = { 0 };
  for (uint32_t d = 0; d < n; d++) {    /* Vulkan 1.2, buffer device addresses, int64, a compute queue; not a CPU */
    VkPhysicalDeviceProperties pr;
    vkGetPhysicalDeviceProperties(pds[d], &pr);
    if (pr.apiVersion < VK_API_VERSION_1_2 || pr.deviceType == VK_PHYSICAL_DEVICE_TYPE_CPU) continue;
    VkPhysicalDeviceVulkan12Features f12 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VULKAN_1_2_FEATURES };
    VkPhysicalDeviceFeatures2 f2 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_FEATURES_2, &f12 };
    vkGetPhysicalDeviceFeatures2(pds[d], &f2);
    if (!f12.bufferDeviceAddress || !f2.features.shaderInt64) continue;
    VkQueueFamilyProperties qp[16];
    uint32_t nq = 16, q = UINT32_MAX;
    vkGetPhysicalDeviceQueueFamilyProperties(pds[d], &nq, qp);
    for (uint32_t i = 0; i < nq; i++) {        /* a compute queue, one without graphics if there is one */
      if (!(qp[i].queueFlags & VK_QUEUE_COMPUTE_BIT)) continue;
      if (q == UINT32_MAX || ((qp[q].queueFlags & VK_QUEUE_GRAPHICS_BIT) && !(qp[i].queueFlags & VK_QUEUE_GRAPHICS_BIT))) q = i;
    }
    if (q == UINT32_MAX) continue;
    const int r = pr.deviceType == VK_PHYSICAL_DEVICE_TYPE_DISCRETE_GPU ? 3 : pr.deviceType == VK_PHYSICAL_DEVICE_TYPE_INTEGRATED_GPU ? 2 : 1;
    if (r > rank) {
      best = (int)d; rank = r; qf = q; have12 = f12;
      snprintf(g->name, sizeof g->name, "%s", pr.deviceName);
    }
  }
  if (best < 0) { vkDestroyInstance(g->inst, NULL); free(g); return NULL; }
  g->pd = pds[best]; g->qf = qf;
  vkGetPhysicalDeviceMemoryProperties(g->pd, &g->mp);
  float prio = 1;
  VkDeviceQueueCreateInfo qci = { VK_STRUCTURE_TYPE_DEVICE_QUEUE_CREATE_INFO, .queueFamilyIndex = qf, .queueCount = 1, .pQueuePriorities = &prio };
  VkPhysicalDeviceVulkan12Features f12 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VULKAN_1_2_FEATURES, .bufferDeviceAddress = 1,
                                           .vulkanMemoryModel = have12.vulkanMemoryModel, .scalarBlockLayout = have12.scalarBlockLayout };
  VkPhysicalDeviceFeatures2 f2 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_FEATURES_2, &f12, .features = { .shaderInt64 = 1 } };
  VkDeviceCreateInfo dci = { VK_STRUCTURE_TYPE_DEVICE_CREATE_INFO, &f2, .queueCreateInfoCount = 1, .pQueueCreateInfos = &qci };
  if (vkCreateDevice(g->pd, &dci, NULL, &g->dev)) { vkDestroyInstance(g->inst, NULL); free(g); return NULL; }
  vkGetDeviceQueue(g->dev, qf, 0, &g->q);
  VkPushConstantRange pcr = { VK_SHADER_STAGE_COMPUTE_BIT, 0, 256 };
  VkPipelineLayoutCreateInfo pli = { VK_STRUCTURE_TYPE_PIPELINE_LAYOUT_CREATE_INFO, .pushConstantRangeCount = 1, .pPushConstantRanges = &pcr };
  pthread_mutex_init(&g->lock, NULL);
  if (vkCreatePipelineLayout(g->dev, &pli, NULL, &g->layout) || !(g->k0 = vulkan_cmd_new(g))) {
    vkDestroyDevice(g->dev, NULL); vkDestroyInstance(g->inst, NULL); free(g); return NULL;
  }
  return g;
}
static vulkan_ctx *vk_g;
static pthread_once_t vk_once = PTHREAD_ONCE_INIT;
static void vk_init(void) { vk_g = vk_make(); }
vulkan_ctx *vulkan_default(void) { pthread_once(&vk_once, vk_init); return vk_g; }
const char *vulkan_device_name(vulkan_ctx *g) { return g ? g->name : "none"; }

int vulkan_alloc(vulkan_ctx *g, vulkan_buf *b, size_t bytes, int where) {
  memset(b, 0, sizeof *b);
  b->size = bytes ? bytes : 4;
  VkBufferCreateInfo bci = { VK_STRUCTURE_TYPE_BUFFER_CREATE_INFO, .size = b->size,
                             .usage = VK_BUFFER_USAGE_TRANSFER_SRC_BIT | VK_BUFFER_USAGE_TRANSFER_DST_BIT |
                                      (where == VULKAN_DEVICE ? VK_BUFFER_USAGE_STORAGE_BUFFER_BIT | VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT : 0) };
  if (vkCreateBuffer(g->dev, &bci, NULL, &b->buf)) { b->buf = VK_NULL_HANDLE; return -1; }
  VkMemoryRequirements mr;
  vkGetBufferMemoryRequirements(g->dev, b->buf, &mr);
  const int mt = mem_type(g, mr.memoryTypeBits, where);
  VkMemoryAllocateFlagsInfo maf = { VK_STRUCTURE_TYPE_MEMORY_ALLOCATE_FLAGS_INFO, .flags = VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT };
  VkMemoryAllocateInfo mai = { VK_STRUCTURE_TYPE_MEMORY_ALLOCATE_INFO, where == VULKAN_DEVICE ? &maf : NULL, mr.size, (uint32_t)mt };
  if (mt < 0 || vkAllocateMemory(g->dev, &mai, NULL, &b->mem)) { b->mem = VK_NULL_HANDLE; vulkan_release(g, b); return -1; }
  if (vkBindBufferMemory(g->dev, b->buf, b->mem, 0)) { vulkan_release(g, b); return -1; }
  if (where == VULKAN_STAGING) {
    if (vkMapMemory(g->dev, b->mem, 0, VK_WHOLE_SIZE, 0, (void **)&b->host)) { vulkan_release(g, b); return -1; }
  } else {
    VkBufferDeviceAddressInfo bai = { VK_STRUCTURE_TYPE_BUFFER_DEVICE_ADDRESS_INFO, .buffer = b->buf };
    b->addr = vkGetBufferDeviceAddress(g->dev, &bai);
  }
  return 0;
}
void vulkan_release(vulkan_ctx *g, vulkan_buf *b) {
  if (b->buf) vkDestroyBuffer(g->dev, b->buf, NULL);
  if (b->mem) vkFreeMemory(g->dev, b->mem, NULL);
  memset(b, 0, sizeof *b);
}

vulkan_cmd *vulkan_cmd_new(vulkan_ctx *g) {
  vulkan_cmd *k = calloc(1, sizeof *k);
  if (!k) return NULL;
  k->g = g;
  VkCommandPoolCreateInfo cpi = { VK_STRUCTURE_TYPE_COMMAND_POOL_CREATE_INFO, .flags = VK_COMMAND_POOL_CREATE_RESET_COMMAND_BUFFER_BIT, .queueFamilyIndex = g->qf };
  VkFenceCreateInfo fci = { VK_STRUCTURE_TYPE_FENCE_CREATE_INFO };
  if (vkCreateCommandPool(g->dev, &cpi, NULL, &k->pool)) { free(k); return NULL; }
  VkCommandBufferAllocateInfo cai = { VK_STRUCTURE_TYPE_COMMAND_BUFFER_ALLOCATE_INFO, .commandPool = k->pool, .level = VK_COMMAND_BUFFER_LEVEL_PRIMARY, .commandBufferCount = 1 };
  if (vkAllocateCommandBuffers(g->dev, &cai, &k->cb) || vkCreateFence(g->dev, &fci, NULL, &k->fence)) {
    vkDestroyCommandPool(g->dev, k->pool, NULL); free(k); return NULL;
  }
  return k;
}
void vulkan_cmd_free(vulkan_cmd *k) {
  if (!k) return;
  vkDestroyFence(k->g->dev, k->fence, NULL);
  vkDestroyCommandPool(k->g->dev, k->pool, NULL);
  free(k);
}
int vulkan_start(vulkan_cmd *k) {
  if (!k) return -1;
  VkCommandBufferBeginInfo bi = { VK_STRUCTURE_TYPE_COMMAND_BUFFER_BEGIN_INFO, .flags = VK_COMMAND_BUFFER_USAGE_ONE_TIME_SUBMIT_BIT };
  k->bound = -1;
  k->recording = !vkBeginCommandBuffer(k->cb, &bi);
  k->failed = !k->recording;
  return k->failed ? -1 : 0;
}
void vulkan_barrier(vulkan_cmd *k) {
  if (!k || k->failed) return;
  VkMemoryBarrier mb = { VK_STRUCTURE_TYPE_MEMORY_BARRIER,
                         .srcAccessMask = VK_ACCESS_SHADER_WRITE_BIT | VK_ACCESS_TRANSFER_WRITE_BIT,
                         .dstAccessMask = VK_ACCESS_SHADER_READ_BIT | VK_ACCESS_SHADER_WRITE_BIT | VK_ACCESS_TRANSFER_READ_BIT | VK_ACCESS_TRANSFER_WRITE_BIT };
  const VkPipelineStageFlags st = VK_PIPELINE_STAGE_COMPUTE_SHADER_BIT | VK_PIPELINE_STAGE_TRANSFER_BIT;
  vkCmdPipelineBarrier(k->cb, st, st, 0, 1, &mb, 0, NULL, 0, NULL);
}
void vulkan_copy(vulkan_cmd *k, const vulkan_buf *src, size_t src_off, const vulkan_buf *dst, size_t dst_off, size_t bytes) {
  if (!k || k->failed || !bytes) return;
  VkBufferCopy r = { src_off, dst_off, bytes };
  vkCmdCopyBuffer(k->cb, src->buf, dst->buf, 1, &r);
}
void vulkan_fill(vulkan_cmd *k, const vulkan_buf *dst, uint32_t word) {
  if (!k || k->failed) return;
  vkCmdFillBuffer(k->cb, dst->buf, 0, VK_WHOLE_SIZE, word);
}
static VkPipeline vk_pipe(vulkan_ctx *g, int i) {
  pthread_mutex_lock(&g->lock);
  if (!g->pipe[i]) {
    VkShaderModuleCreateInfo smi = { VK_STRUCTURE_TYPE_SHADER_MODULE_CREATE_INFO, .codeSize = ilk_vulkan_spv_bytes[i], .pCode = ilk_vulkan_spv[i] };
    VkShaderModule sm;
    if (!vkCreateShaderModule(g->dev, &smi, NULL, &sm)) {
      VkComputePipelineCreateInfo cpi = { VK_STRUCTURE_TYPE_COMPUTE_PIPELINE_CREATE_INFO,
        .stage = { VK_STRUCTURE_TYPE_PIPELINE_SHADER_STAGE_CREATE_INFO, .stage = VK_SHADER_STAGE_COMPUTE_BIT, .module = sm, .pName = "main" },
        .layout = g->layout };
      if (vkCreateComputePipelines(g->dev, VK_NULL_HANDLE, 1, &cpi, NULL, &g->pipe[i])) g->pipe[i] = VK_NULL_HANDLE;
      vkDestroyShaderModule(g->dev, sm, NULL);
    }
  }
  VkPipeline p = g->pipe[i];
  pthread_mutex_unlock(&g->lock);
  return p;
}
void vulkan_dispatch(vulkan_cmd *k, int pipe, const void *pc, uint32_t size, uint32_t gx, uint32_t gy, uint32_t gz) {
  if (!k || k->failed || !gx || !gy || !gz) return;
  if (pipe < 0 || pipe >= ilk_vulkan_count || pipe >= 64) { k->failed = 1; return; }
  if (k->bound != pipe) {
    VkPipeline p = vk_pipe(k->g, pipe);
    if (!p) { k->failed = 1; return; }
    vkCmdBindPipeline(k->cb, VK_PIPELINE_BIND_POINT_COMPUTE, p);
    k->bound = pipe;
  }
  vkCmdPushConstants(k->cb, k->g->layout, VK_SHADER_STAGE_COMPUTE_BIT, 0, size, pc);
  vkCmdDispatch(k->cb, gx, gy, gz);
}
int vulkan_submit_wait(vulkan_cmd *k) {
  if (!k) return -1;
  vulkan_ctx *g = k->g;
  if (k->n) {                           /* the checker's buffers come back, guards included */
    vulkan_barrier(k);
    for (int i = 0; i < k->n && !k->failed; i++) {
      VkBufferCopy r = { 0, 0, k->tx[i].bytes };
      vkCmdCopyBuffer(k->cb, k->tx[i].dev, k->tx[i].stage, 1, &r);
    }
    k->n = 0;
  }
  if (!k->failed) {
    VkMemoryBarrier mb = { VK_STRUCTURE_TYPE_MEMORY_BARRIER, .srcAccessMask = VK_ACCESS_SHADER_WRITE_BIT | VK_ACCESS_TRANSFER_WRITE_BIT,
                           .dstAccessMask = VK_ACCESS_HOST_READ_BIT };
    vkCmdPipelineBarrier(k->cb, VK_PIPELINE_STAGE_COMPUTE_SHADER_BIT | VK_PIPELINE_STAGE_TRANSFER_BIT, VK_PIPELINE_STAGE_HOST_BIT,
                         0, 1, &mb, 0, NULL, 0, NULL);
  }
  if (!k->recording) return -1;
  k->recording = 0;
  if (vkEndCommandBuffer(k->cb) || k->failed) return -1;
  VkSubmitInfo si = { VK_STRUCTURE_TYPE_SUBMIT_INFO, .commandBufferCount = 1, .pCommandBuffers = &k->cb };
  pthread_mutex_lock(&g->lock);
  VkResult r = vkQueueSubmit(g->q, 1, &si, k->fence);
  pthread_mutex_unlock(&g->lock);
  if (r) return -1;
  r = vkWaitForFences(g->dev, 1, &k->fence, VK_TRUE, UINT64_MAX);
  vkResetFences(g->dev, 1, &k->fence);
  return r ? -1 : 0;
}

vulkan_cmd *vulkan_begin(vulkan_ctx *g) {
  vulkan_cmd *k = g->k0;
  if (vulkan_start(k)) return k;        /* failed: dispatches are skipped and submit_wait reports it */
  for (int i = 0; i < k->n; i++) {
    VkBufferCopy r = { 0, 0, k->tx[i].bytes };
    vkCmdCopyBuffer(k->cb, k->tx[i].stage, k->tx[i].dev, 1, &r);
  }
  vulkan_barrier(k);
  return k;
}
void vulkan_tmp_in(vulkan_ctx *g, vulkan_tmp *t, const void *src, size_t bytes, int copy) {
  memset(t, 0, sizeof *t);
  if (!src) return;
  const size_t n = bytes + 2 * VULKAN_GUARD;
  vulkan_cmd *k = g->k0;
  if (k->n == VULKAN_PENDING || vulkan_alloc(g, &t->b, n, VULKAN_DEVICE) || vulkan_alloc(g, &t->s, n, VULKAN_STAGING)) {
    fprintf(stderr, "vulkan: cannot allocate a %zu-byte checker buffer\n", n);
    abort();
  }
  t->owned = 1; t->bytes = bytes; t->addr = t->b.addr + VULKAN_GUARD;
  memset(t->s.host, 0xFF, VULKAN_GUARD);
  memset(t->s.host + VULKAN_GUARD + bytes, 0xFF, VULKAN_GUARD);
  if (copy) memcpy(t->s.host + VULKAN_GUARD, src, bytes); else memset(t->s.host + VULKAN_GUARD, 0xFF, bytes);
  k->tx[k->n].dev = t->b.buf; k->tx[k->n].stage = t->s.buf; k->tx[k->n].bytes = n; k->n++;
}
void vulkan_tmp_out(vulkan_tmp *t, void *dst) { if (t->owned && dst) memcpy(dst, t->s.host + VULKAN_GUARD, t->bytes); }
void vulkan_tmp_free(vulkan_ctx *g, vulkan_tmp *t) {
  if (!t->owned) return;
  for (size_t i = 0; i < VULKAN_GUARD; i++)
    if (t->s.host[i] != 0xFF || t->s.host[VULKAN_GUARD + t->bytes + i] != 0xFF) { ilk_guard_violations++; break; }
  vulkan_cmd *k = g->k0;                /* not sent yet (no submit since): forget it */
  for (int i = 0; i < k->n; i++)
    if (k->tx[i].dev == t->b.buf) { k->tx[i] = k->tx[--k->n]; break; }
  vulkan_release(g, &t->b);
  vulkan_release(g, &t->s);
  t->owned = 0;
}

mayaz_gpu *mayaz_gpu_open(mayaz_model *m) {
  vulkan_ctx *g = vulkan_default();
  if (!g || !m) return NULL;
  mayaz_gpu *G = calloc(1, sizeof *G);
  if (!G) return NULL;
  G->g = g; G->host_w = m->packed;
  const long Lp = MAXL;
  G->a_floats = 256 * Lp * 4 + 512 * Lp + Lp * 256 + 768 * Lp + 384 * Lp + 6 * Lp * Lp + 64 * Lp + 4 * Lp
                + 512 * 32 + 512 * 64 + 256 * 32 * 3 + 256 * 64 * 2 + 4096 + 3 * VULKAN_IO;
  vulkan_buf up = { 0 };
  const size_t wb = m->packed_floats * 4;
  if (!(G->k = vulkan_cmd_new(g)) || vulkan_alloc(g, &G->w, wb, VULKAN_DEVICE) || vulkan_alloc(g, &G->a, G->a_floats * 4, VULKAN_DEVICE)
      || vulkan_alloc(g, &G->io, 3 * VULKAN_IO * 4, VULKAN_STAGING) || vulkan_alloc(g, &up, wb, VULKAN_STAGING)) goto bad;
  memcpy(up.host, m->packed, wb);       /* the weights, once: staging, then device memory */
  if (vulkan_start(G->k)) goto bad;
  vulkan_copy(G->k, &up, 0, &G->w, 0, wb);
  vulkan_fill(G->k, &G->a, 0);
  if (vulkan_submit_wait(G->k)) goto bad;
  vulkan_release(g, &up);
  return G;
bad:
  vulkan_release(g, &up);
  mayaz_gpu_close(G);
  return NULL;
}
void mayaz_gpu_close(mayaz_gpu *G) {
  if (!G) return;
  vulkan_release(G->g, &G->w); vulkan_release(G->g, &G->a); vulkan_release(G->g, &G->io);
  vulkan_cmd_free(G->k);
  free(G);
}
void mayaz_gpu_poison(mayaz_gpu *G) {
  memset(G->io.host, 0xFF, G->io.size);
  if (!vulkan_start(G->k)) { vulkan_fill(G->k, &G->a, 0x7FC00000u); vulkan_submit_wait(G->k); }
}
