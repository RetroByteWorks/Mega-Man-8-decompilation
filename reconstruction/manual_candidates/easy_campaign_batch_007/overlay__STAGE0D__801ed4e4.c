/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801ed4e4.
 * Dynamic queue rank: 13; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801ed4e4(int param_1,u16 param_2)

{
  *(u8 *)(param_1 + 0x27) = 9;
  *(u16 *)(param_1 + 0x2c) = DAT_8017035a;
  func_0x80105120(param_1,param_2,*(u8 *)(param_1 + 0x52));
  func_0x8010544c(param_1,0xc);
  return;
}
