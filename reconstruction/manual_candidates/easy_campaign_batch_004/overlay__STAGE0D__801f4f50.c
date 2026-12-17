/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801f4f50.
 * Dynamic queue rank: 18; target instructions: 18.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_004_types.h"

void FUN_801f4f50(int param_1)

{
  FUN_801f72b4();
  if (DAT_801b29a0 != '\0') {
    *(u8 *)(param_1 + 1) = 2;
    *(u8 *)(param_1 + 0x54) = 1;
  }
  return;
}
