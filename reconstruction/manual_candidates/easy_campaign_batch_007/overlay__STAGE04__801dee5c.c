/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE04:801dee5c.
 * Dynamic queue rank: 11; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

void FUN_801dee5c(int param_1)

{
  FUN_801df038();
  *(u8 *)(param_1 + 0x26) = 5;
  *(u32 *)(param_1 + 0x14) = 0;
  *(u32 *)(param_1 + 0x18) = 0x20000;
  func_0x8012a5fc(param_1,4);
  *(u8 *)(param_1 + 1) = 3;
  return;
}
