/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0C:801dcb88.
 * Dynamic queue rank: 12; target instructions: 19.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_005_types.h"

void FUN_801dcb88(int param_1)

{
  int iVar1;
  
  iVar1 = FUN_801dd25c();
  if (iVar1 != 0) {
    *(u8 *)(param_1 + 0x24) = *(u8 *)(iVar1 + 0x24);
    *(u32 *)(param_1 + 0xc) = *(u32 *)(iVar1 + 0xc);
  }
  return;
}
