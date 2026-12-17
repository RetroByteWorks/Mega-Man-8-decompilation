/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE04:801e091c.
 * Dynamic queue rank: 34; target instructions: 21.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

void FUN_801e091c(int param_1)

{
  int iVar1;
  
  iVar1 = FUN_801e0fd8(param_1,5);
  if (iVar1 == 0) {
    *(u8 *)(param_1 + 1) = 6;
    *(u8 *)(param_1 + 2) = 1;
  }
  else {
    FUN_801e0ee0(param_1,*(u32 *)(param_1 + 0x4c),0);
  }
  return;
}
