/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE03:801e81c8.
 * Dynamic queue rank: 12; target instructions: 25.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_010_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e81c8(int param_1)

{
  short sVar1;
  
  if (0xe7 < (int)*(short *)(param_1 + 0x12) - (int)DAT_801d291c) {
    *(u8 *)(param_1 + 2) = 5;
    sVar1 = DAT_801d291c;
    *(u32 *)(param_1 + 0x18) = 0xffff0000;
    *(u32 *)(param_1 + 0x1c) = 0x752d;
    *(u32 *)(param_1 + 0x20) = 0xfffff800;
    *(u8 *)(param_1 + 0x44) = 0x3c;
    *(u8 *)(param_1 + 0x4a) = 4;
    *(short *)(param_1 + 0x12) = sVar1 + 0xe8;
  }
  return;
}
