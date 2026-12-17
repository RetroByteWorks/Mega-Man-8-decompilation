/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0A:801da764.
 * Dynamic queue rank: 20; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_006_types.h"

void FUN_801da764(int param_1,int param_2)

{
  if ((*(uint *)(param_1 + 0x1c) & 0x80000000) == (param_2 - *(int *)(param_1 + 0x14) & 0x80000000U)
     ) {
    *(uint *)(param_1 + 0x14) = *(int *)(param_1 + 0x14) + *(uint *)(param_1 + 0x1c);
  }
  else {
    *(int *)(param_1 + 0x14) = param_2;
  }
  func_0x80104ccc(param_1);
  return;
}
