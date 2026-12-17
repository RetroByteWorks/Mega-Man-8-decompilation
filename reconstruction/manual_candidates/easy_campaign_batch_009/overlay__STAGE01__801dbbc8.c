/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE01:801dbbc8.
 * Dynamic queue rank: 5; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_009_types.h"

void FUN_801dbbc8(int param_1)

{
  *(u32 **)(param_1 + 0x38) = &DAT_801e6890;
  while (func_0x80106214(param_1), (*(u8 *)(param_1 + 0x33) & 0x80) == 0) {
    *(short *)(param_1 + 0x12) = *(short *)(param_1 + 0x12) + 1;
  }
  return;
}
