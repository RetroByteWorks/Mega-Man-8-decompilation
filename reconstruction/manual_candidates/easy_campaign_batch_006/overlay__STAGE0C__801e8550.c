/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0C:801e8550.
 * Dynamic queue rank: 7; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_006_types.h"

void FUN_801e8550(int param_1,int param_2,int param_3)

{
  if ((param_2 <= *(int *)(param_1 + 0x14)) ||
     (param_2 = -param_2, *(int *)(param_1 + 0x14) <= param_2)) {
    *(int *)(param_1 + 0x14) = param_2;
  }
  if ((param_3 <= *(int *)(param_1 + 0x18)) ||
     (param_3 = -param_3, *(int *)(param_1 + 0x18) <= param_3)) {
    *(int *)(param_1 + 0x18) = param_3;
  }
  return;
}
