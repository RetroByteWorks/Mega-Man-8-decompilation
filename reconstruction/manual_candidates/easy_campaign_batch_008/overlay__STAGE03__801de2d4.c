/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE03:801de2d4.
 * Dynamic queue rank: 43; target instructions: 23.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801de2d4(int param_1)

{
  func_0x80104c9c();
  if ((*(uint *)(param_1 + 0x14) & 0x80000000) == (*(uint *)(param_1 + 0x1c) & 0x80000000)) {
    *(u8 *)(param_1 + 2) = 2;
    *(u8 *)(param_1 + 3) = 0;
    *(u32 *)(param_1 + 0x14) = 0;
    func_0x8010488c(param_1,1);
  }
  return;
}
