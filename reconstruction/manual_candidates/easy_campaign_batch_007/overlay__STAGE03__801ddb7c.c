/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE03:801ddb7c.
 * Dynamic queue rank: 18; target instructions: 21.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

int FUN_801ddb7c(uint param_1,int param_2)

{
  int iVar1;
  uint uVar2;
  
  if ((param_1 & 0x40) == 0) {
    iVar1 = (param_1 & 0x3f) << 1;
  }
  else {
    iVar1 = (0x40 - (param_1 & 0x3f)) * 2;
  }
  uVar2 = (uint)*(ushort *)(iVar1 + -0x7fec6a10);
  if ((param_1 & 0x80) == 0) {
    uVar2 = -uVar2;
  }
  return uVar2 * ((param_2 << 0x10) >> 0xf);
}
