/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0A:801de264.
 * Dynamic queue rank: 20; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_009__mm8_easy_campaign_batch_009_types.h"

void FUN_801de264(int param_1)

{
  *(u32 **)(param_1 + 0x3c) = &DAT_801e1e20;
  *(u32 **)(param_1 + 0x38) = &DAT_801e1e20;
  *(u8 *)(param_1 + 0x50) = 0;
  *(u8 *)(param_1 + 0x53) = 0;
  *(u8 *)(param_1 + 0x54) = 0;
  *(u8 *)(param_1 + 2) = 1;
  *(u8 *)(param_1 + 3) = 0;
  *(u8 *)(param_1 + 4) = 0;
  FUN_801df50c();
  FUN_801e14e0(param_1,0);
  return;
}
