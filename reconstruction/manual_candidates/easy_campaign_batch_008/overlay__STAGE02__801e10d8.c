/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE02:801e10d8.
 * Dynamic queue rank: 4; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801e10d8(int param_1)

{
  uint uVar1;
  
  if (*(char *)(param_1 + 0x30) == '\x19') {
    uVar1 = (uint)*(u8 *)(param_1 + 0x5c);
    if ((*(u8 *)(param_1 + 0x25) & 0x40) != 0) {
      uVar1 = -uVar1;
    }
    func_0x801048dc(param_1,0x19,(uVar1 + 0x48 & 0xff) >> 4);
  }
  return;
}
