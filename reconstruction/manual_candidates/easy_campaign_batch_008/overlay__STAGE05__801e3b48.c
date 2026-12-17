/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE05:801e3b48.
 * Dynamic queue rank: 14; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801e3b48(void)

{
  ushort uVar1;
  u8 *puVar2;
  
  puVar2 = (u8 *)func_0x8010559c();
  if (puVar2 != (u8 *)0x0) {
    *puVar2 = 1;
    puVar2[6] = 0x4a;
    puVar2[7] = 0;
    *(u16 *)(puVar2 + 0xe) = 0x4d0;
    uVar1 = func_0x80104d68();
    *(ushort *)(puVar2 + 0x12) = (uVar1 & 0xf) + 0x360;
  }
  return;
}
