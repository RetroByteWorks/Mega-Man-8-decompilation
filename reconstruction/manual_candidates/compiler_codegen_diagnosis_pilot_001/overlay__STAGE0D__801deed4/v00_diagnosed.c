/* Diagnosis-driven pilot; original source preserved. */
/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801deed4.
 * Dynamic queue rank: 10; target instructions: 18.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_004__mm8_easy_campaign_batch_004_types.h"

void FUN_801deed4(int param_1)

{
  short sVar1;
  u8 bVar2;
  
  bVar2 = *(char *)(param_1 + 0x5a) + 1;
  *(u8 *)(param_1 + 0x5a) = bVar2;
  if ((bVar2 & 7) == 0) {
    if ((bVar2 & 0x10) != 0) {
      sVar1 = *(short *)(param_1 + 0x12) + 1;
    } else {
      sVar1 = *(short *)(param_1 + 0x12) + -1;
    }
    *(short *)(param_1 + 0x12) = sVar1;
  }
  return;
}
