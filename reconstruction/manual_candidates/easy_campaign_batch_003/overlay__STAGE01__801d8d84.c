/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE01:801d8d84.
 * Dynamic queue rank: 9; target instructions: 17.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_003_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

u32 FUN_801d8d84(int param_1)

{
  u32 uVar1;
  
  if (*(char *)(param_1 + 0x59) == '\0') {
    uVar1 = 0;
  }
  else {
    uVar1 = 2;
    if (*(int *)(DAT_8016d404 + 0xc) < *(int *)(param_1 + 0xc)) {
      uVar1 = 1;
    }
  }
  return uVar1;
}
