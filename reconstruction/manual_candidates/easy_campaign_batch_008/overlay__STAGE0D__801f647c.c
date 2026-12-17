/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801f647c.
 * Dynamic queue rank: 2; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801f647c(int param_1)

{
  func_0x80104c34();
  *(char *)(param_1 + 0x54) = *(char *)(param_1 + 0x54) + -1;
  if (*(char *)(param_1 + 0x54) == '\0') {
    *(u8 *)(param_1 + 0x54) = 0x14;
    *(char *)(param_1 + 1) = *(char *)(param_1 + 1) + '\x01';
  }
  return;
}
