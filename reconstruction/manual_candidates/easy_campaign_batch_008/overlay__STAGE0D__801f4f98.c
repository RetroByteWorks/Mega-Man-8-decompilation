/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801f4f98.
 * Dynamic queue rank: 41; target instructions: 23.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801f4f98(int param_1)

{
  u8 bVar1;
  
  FUN_801f72b4();
  *(char *)(param_1 + 0x54) = *(char *)(param_1 + 0x54) + -1;
  if (*(char *)(param_1 + 0x54) == '\0') {
    bVar1 = func_0x80104d68();
    *(u8 *)(param_1 + 1) = (bVar1 & 3) + 3;
  }
  return;
}
