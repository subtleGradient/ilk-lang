/* Vulkan probe on the Asahi driver: device facts, then the costs that decide whether a ~1 ms decision can win on the
   GPU: a submit round trip, and N dependent dispatches with and without barriers.
   Build: glslc -O --target-env=vulkan1.3 -o vk_probe.spv vk_probe.comp
          gcc -O2 -I../../ilk/third_party/vulkan-headers-1.4.363/include -o vk_probe vk_probe.c -lvulkan */
#include <vulkan/vulkan.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define CK(x) do { VkResult r_ = (x); if (r_) { fprintf(stderr, "%s -> %d\n", #x, r_); exit(1); } } while (0)
static double now_us(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e6 + t.tv_nsec / 1e3; }
static int cmpd(const void *a, const void *b) { double x = *(const double *)a, y = *(const double *)b; return (x > y) - (x < y); }

int main(void) {
  VkApplicationInfo app = { VK_STRUCTURE_TYPE_APPLICATION_INFO, .apiVersion = VK_API_VERSION_1_3 };
  VkInstanceCreateInfo ici = { VK_STRUCTURE_TYPE_INSTANCE_CREATE_INFO, .pApplicationInfo = &app };
  VkInstance inst; CK(vkCreateInstance(&ici, NULL, &inst));
  uint32_t n = 1; VkPhysicalDevice pd; vkEnumeratePhysicalDevices(inst, &n, &pd);
  VkPhysicalDeviceSubgroupProperties sg = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SUBGROUP_PROPERTIES };
  VkPhysicalDeviceProperties2 p2 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PROPERTIES_2, &sg };
  vkGetPhysicalDeviceProperties2(pd, &p2);
  VkPhysicalDeviceProperties *p = &p2.properties;
  printf("device: %s · api %u.%u.%u · driver 0x%x\n", p->deviceName, VK_API_VERSION_MAJOR(p->apiVersion),
         VK_API_VERSION_MINOR(p->apiVersion), VK_API_VERSION_PATCH(p->apiVersion), p->driverVersion);
  printf("compute: shared %u B · invocations %u · size %u,%u,%u · push constants %u B · timestampPeriod %.2f ns\n",
         p->limits.maxComputeSharedMemorySize, p->limits.maxComputeWorkGroupInvocations, p->limits.maxComputeWorkGroupSize[0],
         p->limits.maxComputeWorkGroupSize[1], p->limits.maxComputeWorkGroupSize[2], p->limits.maxPushConstantsSize,
         p->limits.timestampPeriod);
  printf("subgroup: size %u · ops 0x%x (arith %d, shuffle %d)\n", sg.subgroupSize, sg.supportedOperations,
         !!(sg.supportedOperations & VK_SUBGROUP_FEATURE_ARITHMETIC_BIT), !!(sg.supportedOperations & VK_SUBGROUP_FEATURE_SHUFFLE_BIT));
  VkPhysicalDeviceVulkan12Features f12 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VULKAN_1_2_FEATURES };
  VkPhysicalDeviceVulkan13Features f13 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VULKAN_1_3_FEATURES, &f12 };
  VkPhysicalDeviceFeatures2 f2 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_FEATURES_2, &f13 };
  vkGetPhysicalDeviceFeatures2(pd, &f2);
  printf("features: bufferDeviceAddress %d · shaderInt64 %d · shaderFloat16 %d · shaderFloat64 %d · scalarBlockLayout %d · sync2 %d\n",
         f12.bufferDeviceAddress, f2.features.shaderInt64, f12.shaderFloat16, f2.features.shaderFloat64,
         f12.scalarBlockLayout, f13.synchronization2);
  uint32_t ne = 0; vkEnumerateDeviceExtensionProperties(pd, NULL, &ne, NULL);
  VkExtensionProperties *ex = calloc(ne, sizeof *ex); vkEnumerateDeviceExtensionProperties(pd, NULL, &ne, ex);
  const char *want[] = { "VK_KHR_push_descriptor", "VK_KHR_cooperative_matrix", "VK_EXT_external_memory_host",
                         "VK_KHR_shader_float_controls", "VK_EXT_subgroup_size_control", "VK_KHR_shader_integer_dot_product" };
  for (unsigned w = 0; w < sizeof want / sizeof *want; w++) {
    int has = 0; for (uint32_t i = 0; i < ne; i++) if (!strcmp(ex[i].extensionName, want[w])) has = 1;
    printf("  %-36s %s\n", want[w], has ? "yes" : "no");
  }
  VkPhysicalDeviceMemoryProperties mp; vkGetPhysicalDeviceMemoryProperties(pd, &mp);
  for (uint32_t i = 0; i < mp.memoryTypeCount; i++)
    printf("memory type %u: heap %u flags 0x%x (heap %.1f GB)\n", i, mp.memoryTypes[i].heapIndex, mp.memoryTypes[i].propertyFlags,
           mp.memoryHeaps[mp.memoryTypes[i].heapIndex].size / 1e9);
  uint32_t nq = 0; vkGetPhysicalDeviceQueueFamilyProperties(pd, &nq, NULL);
  VkQueueFamilyProperties qf[8]; vkGetPhysicalDeviceQueueFamilyProperties(pd, &nq, qf);
  uint32_t qi = 0; while (!(qf[qi].queueFlags & VK_QUEUE_COMPUTE_BIT)) qi++;
  printf("queue family %u: flags 0x%x count %u timestampValidBits %u\n", qi, qf[qi].queueFlags, qf[qi].queueCount, qf[qi].timestampValidBits);

  float prio = 1;
  VkDeviceQueueCreateInfo qci = { VK_STRUCTURE_TYPE_DEVICE_QUEUE_CREATE_INFO, .queueFamilyIndex = qi, .queueCount = 1, .pQueuePriorities = &prio };
  VkPhysicalDeviceVulkan12Features e12 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VULKAN_1_2_FEATURES, .bufferDeviceAddress = 1 };
  VkPhysicalDeviceVulkan13Features e13 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VULKAN_1_3_FEATURES, &e12, .synchronization2 = 1 };
  VkDeviceCreateInfo dci = { VK_STRUCTURE_TYPE_DEVICE_CREATE_INFO, &e13, .queueCreateInfoCount = 1, .pQueueCreateInfos = &qci };
  VkDevice dev; CK(vkCreateDevice(pd, &dci, NULL, &dev));
  VkQueue q; vkGetDeviceQueue(dev, qi, 0, &q);

  /* one host-visible buffer with a device address */
  VkBufferCreateInfo bci = { VK_STRUCTURE_TYPE_BUFFER_CREATE_INFO, .size = 1 << 20,
                             .usage = VK_BUFFER_USAGE_STORAGE_BUFFER_BIT | VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT };
  VkBuffer buf; CK(vkCreateBuffer(dev, &bci, NULL, &buf));
  VkMemoryRequirements mr; vkGetBufferMemoryRequirements(dev, buf, &mr);
  uint32_t mt = 0; while (!((mr.memoryTypeBits >> mt) & 1) || !(mp.memoryTypes[mt].propertyFlags & VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT)) mt++;
  VkMemoryAllocateFlagsInfo maf = { VK_STRUCTURE_TYPE_MEMORY_ALLOCATE_FLAGS_INFO, .flags = VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT };
  VkMemoryAllocateInfo mai = { VK_STRUCTURE_TYPE_MEMORY_ALLOCATE_INFO, &maf, mr.size, mt };
  VkDeviceMemory mem; CK(vkAllocateMemory(dev, &mai, NULL, &mem)); CK(vkBindBufferMemory(dev, buf, mem, 0));
  float *host; CK(vkMapMemory(dev, mem, 0, VK_WHOLE_SIZE, 0, (void **)&host));
  VkBufferDeviceAddressInfo bai = { VK_STRUCTURE_TYPE_BUFFER_DEVICE_ADDRESS_INFO, .buffer = buf };
  VkDeviceAddress addr = vkGetBufferDeviceAddress(dev, &bai);
  printf("buffer: memory type %u, device address 0x%llx, host %p\n", mt, (unsigned long long)addr, (void *)host);

  FILE *f = fopen("vk_probe.spv", "rb"); fseek(f, 0, SEEK_END); long sz = ftell(f); rewind(f);
  uint32_t *code = malloc(sz); if (fread(code, 1, sz, f) != (size_t)sz) return 1; fclose(f);
  VkShaderModuleCreateInfo smi = { VK_STRUCTURE_TYPE_SHADER_MODULE_CREATE_INFO, .codeSize = sz, .pCode = code };
  VkShaderModule sm; CK(vkCreateShaderModule(dev, &smi, NULL, &sm));
  VkPushConstantRange pcr = { VK_SHADER_STAGE_COMPUTE_BIT, 0, 16 };
  VkPipelineLayoutCreateInfo pli = { VK_STRUCTURE_TYPE_PIPELINE_LAYOUT_CREATE_INFO, .pushConstantRangeCount = 1, .pPushConstantRanges = &pcr };
  VkPipelineLayout pl; CK(vkCreatePipelineLayout(dev, &pli, NULL, &pl));
  VkComputePipelineCreateInfo cpi = { VK_STRUCTURE_TYPE_COMPUTE_PIPELINE_CREATE_INFO,
    .stage = { VK_STRUCTURE_TYPE_PIPELINE_SHADER_STAGE_CREATE_INFO, .stage = VK_SHADER_STAGE_COMPUTE_BIT, .module = sm, .pName = "main" }, .layout = pl };
  VkPipeline pipe; CK(vkCreateComputePipelines(dev, VK_NULL_HANDLE, 1, &cpi, NULL, &pipe));

  VkCommandPoolCreateInfo cpci = { VK_STRUCTURE_TYPE_COMMAND_POOL_CREATE_INFO, .flags = VK_COMMAND_POOL_CREATE_RESET_COMMAND_BUFFER_BIT, .queueFamilyIndex = qi };
  VkCommandPool pool; CK(vkCreateCommandPool(dev, &cpci, NULL, &pool));
  VkCommandBufferAllocateInfo cbai = { VK_STRUCTURE_TYPE_COMMAND_BUFFER_ALLOCATE_INFO, .commandPool = pool, .level = VK_COMMAND_BUFFER_LEVEL_PRIMARY, .commandBufferCount = 4 };
  VkCommandBuffer cb[4]; CK(vkAllocateCommandBuffers(dev, &cbai, cb));
  VkFenceCreateInfo fci = { VK_STRUCTURE_TYPE_FENCE_CREATE_INFO };
  VkFence fence; CK(vkCreateFence(dev, &fci, NULL, &fence));
  VkMemoryBarrier mb = { VK_STRUCTURE_TYPE_MEMORY_BARRIER, .srcAccessMask = VK_ACCESS_SHADER_WRITE_BIT, .dstAccessMask = VK_ACCESS_SHADER_READ_BIT | VK_ACCESS_SHADER_WRITE_BIT };
  const int N = 200;
  struct { uint64_t a; int32_t n, k; } pc = { addr, 256, 0 };
  /* cb0 empty · cb1 one dispatch · cb2 N dispatches with barriers · cb3 N dispatches, no barriers */
  VkCommandBufferBeginInfo bi = { VK_STRUCTURE_TYPE_COMMAND_BUFFER_BEGIN_INFO };
  for (int c = 0; c < 4; c++) {
    CK(vkBeginCommandBuffer(cb[c], &bi));
    int count = c == 0 ? 0 : c == 1 ? 1 : N;
    if (count) vkCmdBindPipeline(cb[c], VK_PIPELINE_BIND_POINT_COMPUTE, pipe);
    for (int i = 0; i < count; i++) {
      pc.k = i;
      vkCmdPushConstants(cb[c], pl, VK_SHADER_STAGE_COMPUTE_BIT, 0, 16, &pc);
      vkCmdDispatch(cb[c], 1, 1, 1);
      if (c == 2) vkCmdPipelineBarrier(cb[c], VK_PIPELINE_STAGE_COMPUTE_SHADER_BIT, VK_PIPELINE_STAGE_COMPUTE_SHADER_BIT, 0, 1, &mb, 0, NULL, 0, NULL);
    }
    CK(vkEndCommandBuffer(cb[c]));
  }
  const char *label[4] = { "empty submit + fence wait", "1 dispatch", "200 dispatches, barrier after each", "200 dispatches, no barriers" };
  for (int c = 0; c < 4; c++) {
    double ts[60];
    for (int r = 0; r < 60; r++) {
      VkSubmitInfo si = { VK_STRUCTURE_TYPE_SUBMIT_INFO, .commandBufferCount = 1, .pCommandBuffers = &cb[c] };
      double t0 = now_us();
      CK(vkQueueSubmit(q, 1, &si, fence)); CK(vkWaitForFences(dev, 1, &fence, 1, UINT64_MAX)); CK(vkResetFences(dev, 1, &fence));
      ts[r] = now_us() - t0;
    }
    qsort(ts + 10, 50, sizeof(double), cmpd);
    printf("%-36s median %8.1f µs  min %8.1f µs%s\n", label[c], ts[35], ts[10], c >= 2 ? "" : "");
    if (c >= 2) printf("%-36s   -> %.2f µs per dispatch\n", "", ts[35] / N);
  }
  printf("check: host[5] = %g (expect 5 + %d = %d)\n", host[5], N - 1, 5 + N - 1);
  return 0;
}
