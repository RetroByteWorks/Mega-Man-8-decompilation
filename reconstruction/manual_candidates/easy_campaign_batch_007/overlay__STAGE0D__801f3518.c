/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801f3518.
 * Dynamic queue rank: 27; target instructions: 21.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

void FUN_801f3518(int param_1)

{
  int iVar1;
  
  iVar1 = *(int *)(param_1 + 0x4c);
  func_0x801049c0();
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(u8 *)(iVar1 + 0x51) = 0xff;
    *(u8 *)(param_1 + 2) = 1;
  }
  return;
}
