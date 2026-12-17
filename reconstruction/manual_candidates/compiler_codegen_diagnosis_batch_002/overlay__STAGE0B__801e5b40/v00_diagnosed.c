/* Diagnosis-driven pilot; original source preserved. */
/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0B:801e5b40.
 * Dynamic queue rank: 20; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_005__mm8_easy_campaign_batch_005_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e5b40(int param_1)

{
  if ((DAT_80170574 & 7) == 0) {
    if ((DAT_80170574 & 0x10) != 0) {
      *(short *)(param_1 + 0x12) = *(short *)(param_1 + 0x12) + 1;
    } else {
      *(short *)(param_1 + 0x12) = *(short *)(param_1 + 0x12) + -1;
    }
  }
  return;
}
