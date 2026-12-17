/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE02:801dd96c.
 * Dynamic queue rank: 1; target instructions: 15.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_002_types.h"

void FUN_801dd96c(int param_1)

{
  if (*(int *)(param_1 + 0x18) < -0x1ffff) {
    *(u32 *)(param_1 + 0x18) = 0xfffe0000;
  }
  else {
    if (*(int *)(param_1 + 0x18) < 0x20000) {
      return;
    }
    *(u32 *)(param_1 + 0x18) = 0x20000;
  }
  *(u32 *)(param_1 + 0x20) = 0;
  return;
}
