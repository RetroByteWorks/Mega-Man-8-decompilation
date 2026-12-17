/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE00:801dae3c.
 * Dynamic queue rank: 8; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_009_types.h"

void FUN_801dae3c(int param_1)

{
  if ((*(short *)(param_1 + 0x2e) < 0) && (*(char *)(param_1 + 0x43) == '\0')) {
    *(u8 *)(param_1 + 0x5e) = 0;
    FUN_801daad8();
    *(u8 *)(param_1 + 2) = 2;
    *(u8 *)(param_1 + 3) = 1;
    *(u8 *)(param_1 + 4) = 0;
  }
  return;
}
