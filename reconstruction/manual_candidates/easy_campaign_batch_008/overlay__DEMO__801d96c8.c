/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:DEMO:801d96c8.
 * Dynamic queue rank: 26; target instructions: 23.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801d96c8(uint param_1,u8 param_2,short param_3,short param_4)

{
  int iVar1;
  
  iVar1 = FUN_801d9b18(1,(&DAT_801dbd9b)[(param_1 & 0xff) * 4],(int)param_3,(int)param_4);
  if (iVar1 != 0) {
    *(u8 *)(iVar1 + 0x39) = param_2;
  }
  return;
}
