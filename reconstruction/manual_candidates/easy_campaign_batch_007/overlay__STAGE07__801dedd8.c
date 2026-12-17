/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE07:801dedd8.
 * Dynamic queue rank: 24; target instructions: 21.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801dedd8(int param_1)

{
  u16 uVar1;
  
  *(u8 *)(param_1 + 1) = 1;
  *(u8 *)(param_1 + 0x27) = 0x57;
  *(u8 *)(param_1 + 0x24) = DAT_80159fbb;
  uVar1 = DAT_801703f6;
  *(u8 *)(param_1 + 0x26) = 0xb;
  *(u8 *)(param_1 + 0x25) = 0;
  *(u16 *)(param_1 + 0x2c) = uVar1;
  func_0x8010488c(param_1,5);
  return;
}
