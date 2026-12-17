/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE04:801dee10.
 * Dynamic queue rank: 8; target instructions: 19.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_005_types.h"

void FUN_801dee10(int param_1)

{
  u8 uVar1;
  
  FUN_801df038();
  uVar1 = 5;
  if ((*(u8 *)(param_1 + 0x53) & 1) != 0) {
    uVar1 = 7;
  }
  *(u8 *)(param_1 + 0x26) = uVar1;
  *(u8 *)(param_1 + 1) = 2;
  return;
}
