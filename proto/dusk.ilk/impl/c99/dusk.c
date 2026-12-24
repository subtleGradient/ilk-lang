/* dusk: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. Little-endian: red is the first byte. */
#include "ilk.h"

void ilk_dusk__c99(int32_t *px, long n)
{
  static const float light[4] = { 1.6f, 1.6f, 1.6f, 1 }, tint[4] = { 0.8f, 0.49f, 0.45f, 1 };
  unsigned char *b = (unsigned char *)px;
  for (long i = 0; i < 4 * n; i++) {
    const float v = b[i] * light[i % 4] * tint[i % 4] + 0.5f;
    b[i] = v < 255 ? (unsigned char)v : 255;
  }
}
