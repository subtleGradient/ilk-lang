#include <vulkan/vulkan.h>
#include <stdio.h>
#include <stdlib.h>
static const char *ty(VkComponentTypeKHR t) {
  switch (t) { case VK_COMPONENT_TYPE_FLOAT16_KHR: return "f16"; case VK_COMPONENT_TYPE_FLOAT32_KHR: return "f32";
    case VK_COMPONENT_TYPE_SINT8_KHR: return "s8"; case VK_COMPONENT_TYPE_SINT32_KHR: return "s32";
    case VK_COMPONENT_TYPE_UINT8_KHR: return "u8"; case VK_COMPONENT_TYPE_UINT32_KHR: return "u32"; default: return "?"; }
}
int main(void) {
  VkApplicationInfo app = { VK_STRUCTURE_TYPE_APPLICATION_INFO, .apiVersion = VK_API_VERSION_1_3 };
  VkInstanceCreateInfo ici = { VK_STRUCTURE_TYPE_INSTANCE_CREATE_INFO, .pApplicationInfo = &app };
  VkInstance inst; vkCreateInstance(&ici, NULL, &inst);
  uint32_t n = 1; VkPhysicalDevice pd; vkEnumeratePhysicalDevices(inst, &n, &pd);
  PFN_vkGetPhysicalDeviceCooperativeMatrixPropertiesKHR f =
    (PFN_vkGetPhysicalDeviceCooperativeMatrixPropertiesKHR)vkGetInstanceProcAddr(inst, "vkGetPhysicalDeviceCooperativeMatrixPropertiesKHR");
  uint32_t c = 0; f(pd, &c, NULL);
  VkCooperativeMatrixPropertiesKHR *p = calloc(c, sizeof *p);
  for (uint32_t i = 0; i < c; i++) p[i].sType = VK_STRUCTURE_TYPE_COOPERATIVE_MATRIX_PROPERTIES_KHR;
  f(pd, &c, p);
  for (uint32_t i = 0; i < c; i++)
    printf("M%u N%u K%u  A %s · B %s · C %s · result %s · scope %d · saturating %d\n", p[i].MSize, p[i].NSize, p[i].KSize,
           ty(p[i].AType), ty(p[i].BType), ty(p[i].CType), ty(p[i].ResultType), p[i].scope, p[i].saturatingAccumulation);
  VkPhysicalDeviceCooperativeMatrixPropertiesKHR cp = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COOPERATIVE_MATRIX_PROPERTIES_KHR };
  VkPhysicalDeviceProperties2 p2 = { VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PROPERTIES_2, &cp };
  vkGetPhysicalDeviceProperties2(pd, &p2);
  printf("cooperativeMatrixSupportedStages 0x%x\n", cp.cooperativeMatrixSupportedStages);
  return 0;
}
