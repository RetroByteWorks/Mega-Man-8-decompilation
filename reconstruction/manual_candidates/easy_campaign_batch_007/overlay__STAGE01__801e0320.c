/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE01:801e0320.
 * Dynamic queue rank: 49; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

void FUN_801e0320(int param_1)

{
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(u8 *)(param_1 + 0x51) = 4;
    *(u8 *)(param_1 + 0x52) = 8;
    func_0x8010488c(param_1,4);
    *(u8 *)(param_1 + 0x43) = 1;
    *(u8 *)(param_1 + 3) = 2;
  }
  return;
}
