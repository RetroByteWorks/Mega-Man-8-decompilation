/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE00:801da8cc.
 * Dynamic queue rank: 9; target instructions: 19.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_005_types.h"

void FUN_801da8cc(int param_1)

{
  if (*(short *)(param_1 + 0x2e) < 0) {
    FUN_801daad8();
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 0x50) = 0x1e;
    *(u8 *)(param_1 + 0x5d) = 0;
  }
  return;
}
