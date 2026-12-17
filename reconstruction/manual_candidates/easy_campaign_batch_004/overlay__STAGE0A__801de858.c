/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0A:801de858.
 * Dynamic queue rank: 1; target instructions: 17.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_004_types.h"

void FUN_801de858(int param_1)

{
  if (*(char *)(param_1 + 0x50) == '\0') {
    FUN_801df50c();
  }
  else {
    *(char *)(param_1 + 0x50) = *(char *)(param_1 + 0x50) + -1;
  }
  return;
}
