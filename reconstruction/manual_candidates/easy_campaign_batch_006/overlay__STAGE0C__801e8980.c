/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0C:801e8980.
 * Dynamic queue rank: 18; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_006_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

bool FUN_801e8980(int param_1)

{
  bool bVar1;
  uint uVar2;
  
  uVar2 = func_0x80104d68();
  bVar1 = *(short *)(param_1 + 0xe) < DAT_8015e24a;
  if ((uVar2 & 0xf) < 10) {
    bVar1 = !bVar1;
  }
  return bVar1;
}
