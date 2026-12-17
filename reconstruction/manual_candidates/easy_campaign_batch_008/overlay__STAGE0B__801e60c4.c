/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0B:801e60c4.
 * Dynamic queue rank: 7; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801e60c4(int param_1)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)func_0x80105734();
  if (puVar1 == (u8 *)0x0) {
    *(u32 *)(param_1 + 0x4c) = 0;
  }
  else {
    *puVar1 = 1;
    puVar1[6] = 0xc;
    puVar1[7] = 0xff;
    *(int *)(puVar1 + 0x4c) = param_1;
    *(u8 **)(param_1 + 0x4c) = puVar1;
  }
  return;
}
