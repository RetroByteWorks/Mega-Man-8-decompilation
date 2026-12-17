/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801ddae8.
 * Dynamic queue rank: 15; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801ddae8(int param_1)

{
  char cVar1;
  
  func_0x80104c34();
  cVar1 = *(char *)(param_1 + 0x50) + -1;
  *(char *)(param_1 + 0x50) = cVar1;
  if (cVar1 == '\0') {
    *(u8 *)(param_1 + 2) = 4;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  FUN_801df14c(param_1);
  return;
}
