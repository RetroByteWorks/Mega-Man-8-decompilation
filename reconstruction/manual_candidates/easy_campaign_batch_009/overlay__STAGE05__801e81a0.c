/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE05:801e81a0.
 * Dynamic queue rank: 1; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_009_types.h"

void FUN_801e81a0(int param_1)

{
  u8 bVar1;
  u8 bVar2;
  
  bVar2 = *(u8 *)(param_1 + 7) & 0xf;
  bVar1 = **(u8 **)(param_1 + 0x14);
  if (bVar2 != 5) {
    *(short *)(param_1 + 0xe) =
         *(short *)(*(int *)(param_1 + 0x18) + 0xe) + *(short *)(param_1 + 0x1c);
    *(short *)(param_1 + 0x12) =
         *(short *)(*(int *)(param_1 + 0x18) + 0x12) + *(short *)(param_1 + 0x20);
    if (1 < bVar2) {
      *(u8 *)(param_1 + 0x25) = bVar1 & 0xc0;
    }
  }
  return;
}
