/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE06:801e03e0.
 * Dynamic queue rank: 2; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_010_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e03e0(int param_1)

{
  func_0x80104d18();
  if ((int)*(short *)(param_1 + 0x12) < DAT_801d291c + 0x80) {
    *(u32 *)(param_1 + 0x18) = 0xfffc0000;
    *(char *)(param_1 + 3) = *(char *)(param_1 + 3) + '\x01';
    func_0x8010488c(param_1,0x14);
  }
  return;
}
