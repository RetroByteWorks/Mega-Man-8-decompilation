/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE03:801e48dc.
 * Dynamic queue rank: 14; target instructions: 17.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_003_types.h"

void FUN_801e48dc(int param_1)

{
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(u8 *)(param_1 + 2) = 2;
    *(u8 *)(param_1 + 0x44) = 0xb4;
  }
  func_0x80107bf4(param_1,&DAT_8015e23c,1);
  return;
}
