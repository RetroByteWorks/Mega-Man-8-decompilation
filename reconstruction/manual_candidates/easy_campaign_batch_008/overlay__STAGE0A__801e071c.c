/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0A:801e071c.
 * Dynamic queue rank: 38; target instructions: 23.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801e071c(int param_1)

{
  char cVar1;
  int iVar2;
  
  if (((*(char *)(param_1 + 0x46) != '\0') &&
      (cVar1 = *(char *)(param_1 + 0x46) + -1, *(char *)(param_1 + 0x46) = cVar1, cVar1 == '\0')) &&
     (iVar2 = func_0x801093fc(param_1 + 0x48), iVar2 != 0)) {
    *(u8 *)(iVar2 + 0x45) = 1;
  }
  return;
}
