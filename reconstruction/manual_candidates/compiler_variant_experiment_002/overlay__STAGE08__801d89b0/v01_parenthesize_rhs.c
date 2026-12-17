/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE08:801d89b0.
 * Dynamic queue rank: 16; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_006__mm8_easy_campaign_batch_006_types.h"

void FUN_801d89b0(int param_1)

{
  char cVar1;
  
  if (*(char *)(param_1 + 3) == '\0') {
    cVar1 = (*(char *)(param_1 + 0x50) + -1);
    *(char *)(param_1 + 0x50) = cVar1;
    if (cVar1 != '\0') {
      return;
    }
    *(u8 *)(param_1 + 3) = 1;
  }
  FUN_801d87e8();
  return;
}
