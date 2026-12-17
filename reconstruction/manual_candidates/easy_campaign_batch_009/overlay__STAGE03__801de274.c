/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE03:801de274.
 * Dynamic queue rank: 3; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_009_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801de274(int param_1)

{
  func_0x80104c34();
  if ((int)*(short *)(param_1 + 0xe) - (int)DAT_801d291a <=
      (int)((uint)*(u8 *)(param_1 + 7) * 0x28 + 0x58)) {
    *(u8 *)(param_1 + 2) = 1;
    *(u8 *)(param_1 + 3) = 0;
  }
  return;
}
