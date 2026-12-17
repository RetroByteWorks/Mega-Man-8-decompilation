/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0B:801dac78.
 * Dynamic queue rank: 6; target instructions: 18.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_004_types.h"

bool FUN_801dac78(int param_1)

{
  ushort uVar1;
  ushort uVar2;
  int iVar3;
  
  if ((*(u8 *)(param_1 + 7) & 0x80) == 0) {
    uVar1 = *(ushort *)(param_1 + 0x4a);
    uVar2 = *(ushort *)(param_1 + 0xe);
    iVar3 = 0x330;
  }
  else {
    uVar1 = *(ushort *)(param_1 + 0xe);
    uVar2 = *(ushort *)(param_1 + 0x4a);
    iVar3 = 0x230;
  }
  return iVar3 <= (int)(((uint)uVar1 - (uint)uVar2) * 0x10000) >> 0x10;
}
