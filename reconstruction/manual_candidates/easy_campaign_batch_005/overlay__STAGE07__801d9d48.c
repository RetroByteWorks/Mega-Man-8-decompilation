/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE07:801d9d48.
 * Dynamic queue rank: 11; target instructions: 19.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_005_types.h"

void FUN_801d9d48(int param_1)

{
  int iVar1;
  
  iVar1 = FUN_801da324();
  if (iVar1 != 0) {
    *(u8 *)(param_1 + 0x24) = *(u8 *)(iVar1 + 0x24);
    *(u32 *)(param_1 + 0xc) = *(u32 *)(iVar1 + 0xc);
  }
  return;
}
