/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE05:801d9b58.
 * Dynamic queue rank: 18; target instructions: 25.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_010_types.h"

void FUN_801d9b58(int param_1)

{
  u8 uVar1;
  u8 *puVar2;
  
  puVar2 = (u8 *)func_0x80105770();
  if (puVar2 != (u8 *)0x0) {
    *puVar2 = 1;
    puVar2[6] = 0x1f;
    *(u32 *)(puVar2 + 0xc) = *(u32 *)(param_1 + 0xc);
    *(u32 *)(puVar2 + 0x10) = *(u32 *)(param_1 + 0x10);
    uVar1 = *(u8 *)(param_1 + 0x25);
    *(int *)(puVar2 + 0x38) = param_1;
    puVar2[0x25] = uVar1;
  }
  return;
}
