/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE01:801e0564.
 * Dynamic queue rank: 10; target instructions: 17.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_003_types.h"

void FUN_801e0564(int param_1)

{
  u8 uVar1;
  uint uVar2;
  
  uVar2 = func_0x80104d68();
  uVar1 = (&DAT_801e6aac)[uVar2 & 7];
  *(u8 *)(param_1 + 3) = 1;
  *(u8 *)(param_1 + 0x50) = uVar1;
  return;
}
