/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE03:801e5c38.
 * Dynamic queue rank: 22; target instructions: 21.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e5c38(int param_1)

{
  *(u8 *)(param_1 + 2) = 1;
  DAT_8015e2cf = 1;
  FUN_801e6100();
  DAT_801d293a = 2;
  *(u32 *)(param_1 + 0x14) = 0x20000;
  *(u32 *)(param_1 + 0x18) = 0;
  return;
}
