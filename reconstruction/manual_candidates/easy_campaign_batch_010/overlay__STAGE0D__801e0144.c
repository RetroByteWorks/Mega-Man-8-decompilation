/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801e0144.
 * Dynamic queue rank: 9; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_010_types.h"

void FUN_801e0144(int param_1)

{
  char cVar1;
  
  cVar1 = *(char *)(param_1 + 0x50) + -1;
  *(char *)(param_1 + 0x50) = cVar1;
  if (cVar1 == '\0') {
    func_0x8010488c(param_1,2);
    *(u8 *)(param_1 + 2) = 3;
  }
  func_0x80103184(param_1);
  func_0x80104a68(param_1);
  return;
}
