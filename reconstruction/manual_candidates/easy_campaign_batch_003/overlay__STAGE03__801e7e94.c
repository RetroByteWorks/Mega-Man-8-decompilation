/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE03:801e7e94.
 * Dynamic queue rank: 15; target instructions: 17.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_003_types.h"

void FUN_801e7e94(int param_1)

{
  *(u8 *)(param_1 + 0x44) = 0x46;
  *(u8 *)(param_1 + 3) = 1;
  *(u8 *)(param_1 + 4) = 0;
  *(u32 *)(param_1 + 0x1c) = 0x40000;
  *(u8 *)(param_1 + 0x4b) = 0;
  *(u8 *)(param_1 + 0x4a) = 1;
  *(u8 *)(param_1 + 0x49) = 1;
  FUN_801e7ed8();
  return;
}
