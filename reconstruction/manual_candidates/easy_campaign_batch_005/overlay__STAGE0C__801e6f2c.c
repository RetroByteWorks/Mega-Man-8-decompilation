/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0C:801e6f2c.
 * Dynamic queue rank: 5; target instructions: 19.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_005_types.h"

void FUN_801e6f2c(int param_1)

{
  short sVar1;
  
  if (*(char *)(param_1 + 3) == '\0') {
    sVar1 = *(short *)(param_1 + 0x56);
    *(short *)(param_1 + 0x56) = sVar1 + -1;
    if (sVar1 == 1) {
      *(u8 *)(param_1 + 0x55) = 1;
      *(char *)(param_1 + 3) = *(char *)(param_1 + 3) + '\x01';
    }
    else {
      *(u8 *)(param_1 + 0x55) = 0;
    }
  }
  return;
}
