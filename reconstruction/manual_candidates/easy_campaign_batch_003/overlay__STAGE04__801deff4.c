/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE04:801deff4.
 * Dynamic queue rank: 16; target instructions: 17.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_003_types.h"

void FUN_801deff4(int param_1)

{
  u32 uVar1;
  
  FUN_801df038();
  *(u8 *)(param_1 + 0x26) = 4;
  uVar1 = *(u32 *)(*(int *)(param_1 + 0x4c) + 0x14);
  *(u8 *)(param_1 + 1) = 5;
  *(u32 *)(param_1 + 0x14) = uVar1;
  return;
}
