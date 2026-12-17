/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE06:801e4ce8.
 * Dynamic queue rank: 14; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e4ce8(int param_1)

{
  *(short *)(param_1 + 0x12) = DAT_801b2988;
  func_0x801049c0();
  if (DAT_801b2988 == 0xed0) {
    func_0x80105864(param_1);
  }
  return;
}
