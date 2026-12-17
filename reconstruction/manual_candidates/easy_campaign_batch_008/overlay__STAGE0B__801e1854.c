/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0B:801e1854.
 * Dynamic queue rank: 34; target instructions: 23.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801e1854(int param_1)

{
  char cVar1;
  
  cVar1 = *(char *)(param_1 + 0x50);
  *(char *)(param_1 + 0x50) = cVar1 + -1;
  if (cVar1 == '\0') {
    *(u32 *)(param_1 + 0x1c) = 0x2000;
    *(u8 *)(param_1 + 4) = 8;
    *(u32 *)(param_1 + 0x14) = 0;
    *(u32 *)(param_1 + 0x18) = 0;
    *(u32 *)(param_1 + 0x20) = 0;
    DAT_801b29a1 = 1;
    func_0x8010544c(param_1,0x1c2);
  }
  return;
}
