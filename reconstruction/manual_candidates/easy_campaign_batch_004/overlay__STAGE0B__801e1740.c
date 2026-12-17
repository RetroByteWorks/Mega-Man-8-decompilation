/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0B:801e1740.
 * Dynamic queue rank: 17; target instructions: 18.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_004_types.h"

void FUN_801e1740(int param_1)

{
  char cVar1;
  
  cVar1 = *(char *)(param_1 + 0x50);
  *(char *)(param_1 + 0x50) = cVar1 + -1;
  if (cVar1 == '\0') {
    func_0x8010544c(param_1,0x1c2);
    *(u8 *)(param_1 + 4) = 5;
  }
  return;
}
