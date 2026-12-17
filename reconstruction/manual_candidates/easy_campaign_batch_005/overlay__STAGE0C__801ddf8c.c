/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0C:801ddf8c.
 * Dynamic queue rank: 18; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_005_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

bool FUN_801ddf8c(int param_1)

{
  short sVar1;
  short sVar2;
  
  sVar1 = *(short *)(param_1 + 0xe);
  sVar2 = DAT_8015e24a;
  if ((*(u8 *)(param_1 + 0x25) & 0x40) == 0) {
    sVar2 = sVar1;
    sVar1 = DAT_8015e24a;
  }
  return sVar2 < sVar1;
}
