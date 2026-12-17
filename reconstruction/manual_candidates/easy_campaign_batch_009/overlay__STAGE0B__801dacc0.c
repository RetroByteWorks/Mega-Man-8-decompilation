/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0B:801dacc0.
 * Dynamic queue rank: 11; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_009_types.h"

void FUN_801dacc0(int param_1)

{
  int iVar1;
  
  if (*(char *)(param_1 + 0x55) == '\x02') {
    *(u32 *)(param_1 + 0x18) = 0xffffc000;
    iVar1 = 0x20000;
  }
  else {
    if (*(int *)(param_1 + 0x18) + 0x2fffU < 0x5fff) goto LAB_801dad08;
    iVar1 = -*(int *)(param_1 + 0x20);
  }
  *(int *)(param_1 + 0x20) = iVar1;
LAB_801dad08:
  func_0x80104ccc();
  return;
}
