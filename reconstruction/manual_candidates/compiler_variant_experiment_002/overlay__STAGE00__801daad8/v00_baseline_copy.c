/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE00:801daad8.
 * Dynamic queue rank: 44; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_007__mm8_easy_campaign_batch_007_types.h"

void FUN_801daad8(int param_1)

{
  *(u8 *)(param_1 + 0x55) = 0;
  if (((*(short *)(param_1 + 0xe) < 0x146f) && ((*(u8 *)(param_1 + 0x25) & 0x40) == 0)) ||
     ((0x14d1 < *(short *)(param_1 + 0xe) && ((*(u8 *)(param_1 + 0x25) & 0x40) != 0)))) {
    *(u8 *)(param_1 + 3) = 1;
    *(u8 *)(param_1 + 0x55) = 1;
  }
  return;
}
