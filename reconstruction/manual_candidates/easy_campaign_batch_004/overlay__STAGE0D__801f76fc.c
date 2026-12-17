/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801f76fc.
 * Dynamic queue rank: 20; target instructions: 18.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_004_types.h"

void FUN_801f76fc(int param_1,int param_2)

{
  if ((*(u8 *)(param_1 + 0x25) & 0x40) != 0) {
    param_2 = -param_2;
  }
  func_0x801048dc(param_1,*(u8 *)(param_1 + 0x30),(param_2 + 0x48U & 0xff) >> 4);
  return;
}
