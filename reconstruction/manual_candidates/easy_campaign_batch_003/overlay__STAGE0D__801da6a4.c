/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801da6a4.
 * Dynamic queue rank: 12; target instructions: 17.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_003_types.h"

void FUN_801da6a4(int param_1)

{
  u8 uVar1;
  uint uVar2;
  
  uVar2 = func_0x80104d68();
  uVar1 = (&DAT_801f810c)[uVar2 & 7];
  *(u8 *)(param_1 + 3) = 1;
  *(u8 *)(param_1 + 0x50) = uVar1;
  return;
}
