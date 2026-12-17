/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801e342c.
 * Dynamic queue rank: 30; target instructions: 23.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

int FUN_801e342c(short param_1,short param_2)

{
  u8 uVar1;
  int iVar2;
  
  iVar2 = func_0x801091a4((int)param_1,(int)param_2,0x80);
  if (iVar2 != 0) {
    *(u8 *)(iVar2 + 0x26) = 3;
    *(u8 *)(iVar2 + 0x27) = 0x34;
    uVar1 = DAT_80159f98;
    *(u8 *)(iVar2 + 0x38) = 0;
    *(u8 *)(iVar2 + 0x24) = uVar1;
  }
  return iVar2;
}
