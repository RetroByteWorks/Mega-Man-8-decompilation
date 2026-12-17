/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE03:801e1124.
 * Dynamic queue rank: 5; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801e1124(int param_1)

{
  if (*(int *)(param_1 + 0x1c) == 0) {
    *(u8 *)(*(int *)(param_1 + 0x4c) + 0x50) = 4;
    *(u32 *)(param_1 + 0x1c) = 0x40;
    *(u8 *)(param_1 + 0x46) = 1;
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
  }
  else {
    *(int *)(param_1 + 0x1c) = *(int *)(param_1 + 0x1c) + -1;
    func_0x80104d18();
  }
  return;
}
