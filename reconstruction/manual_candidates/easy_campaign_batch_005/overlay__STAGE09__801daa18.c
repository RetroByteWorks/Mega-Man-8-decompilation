/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE09:801daa18.
 * Dynamic queue rank: 3; target instructions: 18.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_005_types.h"

void FUN_801daa18(int param_1)

{
  FUN_801daf5c();
  if (*(char *)(param_1 + 3) == '\x03') {
    *(u8 *)(param_1 + 2) = 7;
    *(u8 *)(param_1 + 3) = 0;
    func_0x801037e0(0x17);
  }
  return;
}
