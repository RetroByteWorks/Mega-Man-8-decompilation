/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE05:801e09a4.
 * Dynamic queue rank: 7; target instructions: 19.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_005_types.h"

int FUN_801e09a4(u32 param_1)

{
  int iVar1;
  
  iVar1 = func_0x8012c108(param_1,0,0,0,0,0);
  if (iVar1 != 0) {
    *(u8 *)(iVar1 + 7) = 0x10;
    *(u8 *)(iVar1 + 0x27) = 0x34;
  }
  return iVar1;
}
