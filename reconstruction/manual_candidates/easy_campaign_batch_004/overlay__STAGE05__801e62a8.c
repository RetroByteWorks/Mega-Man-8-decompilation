/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE05:801e62a8.
 * Dynamic queue rank: 5; target instructions: 18.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_004_types.h"

void FUN_801e62a8(int param_1)

{
  if (0x1ffff < *(int *)(param_1 + 0x18)) {
    *(u32 *)(param_1 + 0x18) = 0x20000;
    *(u32 *)(param_1 + 0x20) = 0;
  }
  if (*(int *)(param_1 + 0x18) < -0x5ffff) {
    *(u32 *)(param_1 + 0x18) = 0xfffa0000;
    *(u32 *)(param_1 + 0x20) = 0;
  }
  return;
}
