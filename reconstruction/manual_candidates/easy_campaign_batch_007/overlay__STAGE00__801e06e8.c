/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE00:801e06e8.
 * Dynamic queue rank: 32; target instructions: 21.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

void FUN_801e06e8(int param_1)

{
  u32 uVar1;
  
  uVar1 = 0xffffc000;
  if (0x8000 < *(int *)(param_1 + 0x18) + 0x4000U) {
    *(int *)(param_1 + 0x20) = -*(int *)(param_1 + 0x20);
    if (0 < *(int *)(param_1 + 0x18)) {
      uVar1 = 0x4000;
    }
    *(u32 *)(param_1 + 0x18) = uVar1;
  }
  func_0x80104ccc();
  return;
}
