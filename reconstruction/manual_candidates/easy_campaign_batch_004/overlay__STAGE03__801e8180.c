/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE03:801e8180.
 * Dynamic queue rank: 16; target instructions: 18.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_004_types.h"

void FUN_801e8180(int param_1)

{
  *(u32 *)(param_1 + 0x20) = 0x1000;
  *(u32 *)(param_1 + 0x1c) = 0xffff0000;
  *(u8 *)(param_1 + 0x4b) = 1;
  if (*(char *)(param_1 + 0x48) != '\0') {
    *(u8 *)(param_1 + 2) = 3;
  }
  FUN_801e81c8();
  return;
}
