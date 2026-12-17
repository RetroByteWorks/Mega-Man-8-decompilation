/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801f2748.
 * Dynamic queue rank: 47; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801f2748(int param_1)

{
  char cVar1;
  
  *(u8 *)(param_1 + 0x53) = *(u8 *)(param_1 + 0x53) ^ 1;
  DAT_801d2936 = 1;
  cVar1 = *(char *)(param_1 + 0x50) + -1;
  *(char *)(param_1 + 0x50) = cVar1;
  if (cVar1 == '\0') {
    *(u8 *)(param_1 + 0x53) = 1;
    FUN_801f2d9c();
  }
  return;
}
