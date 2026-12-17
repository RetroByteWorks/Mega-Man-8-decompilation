/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE06:801decc0.
 * Dynamic queue rank: 9; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801decc0(int param_1)

{
  char cVar1;
  
  cVar1 = *(char *)(param_1 + 0x50) + -1;
  *(char *)(param_1 + 0x50) = cVar1;
  if (cVar1 == '\0') {
    func_0x8010544c(param_1,0x14a);
    *(u8 *)(param_1 + 2) = 1;
  }
  FUN_801def84(param_1);
  return;
}
