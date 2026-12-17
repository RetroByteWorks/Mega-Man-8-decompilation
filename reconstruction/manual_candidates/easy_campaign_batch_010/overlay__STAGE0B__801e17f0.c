/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0B:801e17f0.
 * Dynamic queue rank: 17; target instructions: 25.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_010_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e17f0(int param_1)

{
  func_0x80104c9c();
  if ((int)*(short *)(param_1 + 0xe) < DAT_801d291a + 0x38) {
    *(short *)(param_1 + 0xe) = DAT_801d291a + 0x38;
    *(u8 *)(param_1 + 0x50) = 0x40;
    *(u32 *)(param_1 + 0x14) = 0;
    *(u32 *)(param_1 + 0x1c) = 0;
    *(u8 *)(param_1 + 4) = 7;
  }
  return;
}
