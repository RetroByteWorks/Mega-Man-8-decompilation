/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE08:801da69c.
 * Dynamic queue rank: 2; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_009_types.h"

void FUN_801da69c(int param_1)

{
  u32 uVar1;
  
  uVar1 = 0x30000;
  if ((0x30000 < *(int *)(param_1 + 0x14)) ||
     (uVar1 = 0xfffd0000, *(int *)(param_1 + 0x14) < -0x30000)) {
    *(u32 *)(param_1 + 0x14) = uVar1;
    *(u32 *)(param_1 + 0x1c) = 0;
  }
  uVar1 = 0x30000;
  if ((0x30000 < *(int *)(param_1 + 0x18)) ||
     (uVar1 = 0xfffd0000, *(int *)(param_1 + 0x18) < -0x30000)) {
    *(u32 *)(param_1 + 0x18) = uVar1;
    *(u32 *)(param_1 + 0x20) = 0;
  }
  return;
}
