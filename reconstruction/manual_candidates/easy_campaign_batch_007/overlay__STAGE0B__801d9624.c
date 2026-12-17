/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0B:801d9624.
 * Dynamic queue rank: 42; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

int FUN_801d9624(int param_1,u8 param_2)

{
  int iVar1;
  
  iVar1 = func_0x8012c108(param_1,param_1 + 0x53,0,0,0,param_2);
  if (iVar1 != 0) {
    *(u8 *)(iVar1 + 7) = 0xf0;
    *(u8 *)(iVar1 + 0x26) = 6;
    *(u16 *)(iVar1 + 0x3a) = 0x80;
  }
  return iVar1;
}
