/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE00:801daa14.
 * Dynamic queue rank: 45; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

void FUN_801daa14(int param_1)

{
  u32 uVar1;
  
  uVar1 = 0x20000;
  *(char *)(param_1 + 4) = *(char *)(param_1 + 4) + '\x01';
  if ((*(u8 *)(param_1 + 0x25) & 0x40) != 0) {
    uVar1 = 0xfffe0000;
  }
  *(u32 *)(param_1 + 0x18) = 0x5c000;
  *(u32 *)(param_1 + 0x14) = uVar1;
  *(u32 *)(param_1 + 0x20) = 0x4000;
  func_0x8010488c(param_1,0xe);
  return;
}
