/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE01:801e3ad0.
 * Dynamic queue rank: 15; target instructions: 19.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_005_types.h"

void FUN_801e3ad0(int param_1)

{
  int iVar1;
  
  iVar1 = func_0x80104d30(param_1,&DAT_8015e23c,0x20);
  if (iVar1 != 0) {
    *(u8 *)(param_1 + 2) = 1;
    func_0x801119e0((int)*(short *)(param_1 + 0xe),0x40);
  }
  return;
}
