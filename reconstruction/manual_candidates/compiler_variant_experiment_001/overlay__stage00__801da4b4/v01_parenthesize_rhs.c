/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE00:801da4b4.
 * Dynamic queue rank: 8; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_006__mm8_easy_campaign_batch_006_types.h"

void FUN_801da4b4(int param_1)

{
  if ((*(u8 *)(param_1 + 0x54) & 1) == 0) {
    *(u8 *)(param_1 + 4) = 2;
    func_0x80111c28();
    *(u8 *)(param_1 + 0x54) = (*(u8 *)(param_1 + 0x54) & 0xfd);
  }
  return;
}
