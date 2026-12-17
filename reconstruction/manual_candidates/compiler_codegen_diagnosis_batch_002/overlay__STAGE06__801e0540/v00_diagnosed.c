/* Diagnosis-driven pilot; original source preserved. */
/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE06:801e0540.
 * Dynamic queue rank: 3; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_006__mm8_easy_campaign_batch_006_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e0540(int param_1)

{
  u32 uVar1;
  
  *(char *)(param_1 + 3) = *(char *)(param_1 + 3) + '\x01';
  uVar1 = 0xfffc0000;
  if (DAT_801d291c + 0x30 <= (int)*(short *)(param_1 + 0x12)) {
    uVar1 = 0x40000;
  }
  *(u32 *)(param_1 + 0x18) = uVar1;
  func_0x80104d18();
  return;
}
