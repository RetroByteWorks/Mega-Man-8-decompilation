/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE00:801e0b08.
 * Dynamic queue rank: 42; target instructions: 23.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801e0b08(u32 param_1)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)func_0x8010559c();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = 6;
    *(u32 *)(puVar1 + 0xc) = 0x14f00000;
    puVar1[7] = 0;
    *(u32 *)(puVar1 + 0x10) = 0x1980000;
    func_0x80105864(param_1);
  }
  return;
}
