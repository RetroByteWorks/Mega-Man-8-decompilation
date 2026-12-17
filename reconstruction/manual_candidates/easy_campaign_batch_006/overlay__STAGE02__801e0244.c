/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE02:801e0244.
 * Dynamic queue rank: 2; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_006_types.h"

void FUN_801e0244(int param_1)

{
  *(u32 *)(param_1 + 0x14) = 0;
  *(u32 *)(param_1 + 0x18) = 0x30000;
  *(u8 *)(param_1 + 0x43) = 1;
  *(u8 *)(param_1 + 0x46) = 1;
  func_0x8010544c(param_1,0xf3);
  *(u8 *)(param_1 + 3) = 1;
  return;
}
