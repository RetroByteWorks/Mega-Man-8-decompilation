/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE09:801d9960.
 * Dynamic queue rank: 45; target instructions: 23.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801d9960(int param_1)

{
  FUN_801daf5c();
  if (*(char *)(param_1 + 3) == '\x03') {
    *(u8 *)(param_1 + 2) = 2;
    *(u8 *)(param_1 + 3) = 0;
    func_0x801037e0(0x13);
    FUN_801dad20(param_1,5,0);
    *(u8 *)(param_1 + 0x25) = 0;
  }
  return;
}
