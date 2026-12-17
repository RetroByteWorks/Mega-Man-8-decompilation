/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE00:801e0998.
 * Dynamic queue rank: 6; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_009__mm8_easy_campaign_batch_009_types.h"

void FUN_801e0998(int param_1,u16 param_2)

{
  u16 uVar1;
  u8 *puVar2;
  
  puVar2 = (u8 *)func_0x801056f4();
  if (puVar2 != (u8 *)0x0) {
    *puVar2 = 1;
    puVar2[6] = 1;
    puVar2[7] = (*(u8 *)(param_1 + 7));
    uVar1 = *(u16 *)(param_1 + 0xe);
    *(u16 *)(puVar2 + 0x12) = param_2;
    *(u16 *)(puVar2 + 0xe) = uVar1;
  }
  return;
}
