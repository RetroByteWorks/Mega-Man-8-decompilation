/* Diagnosis-driven pilot; original source preserved. */
/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE06:801e0c34.
 * Dynamic queue rank: 25; target instructions: 21.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_007__mm8_easy_campaign_batch_007_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e0c34(int param_1)

{
  func_0x80104d18();
  if (DAT_801d291c + 0x80 <= (int)*(short *)(param_1 + 0x12)) {
    *(char *)(param_1 + 3) = *(char *)(param_1 + 3) + '\x01';
  }
  return;
}
