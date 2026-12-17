/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0A:801dde8c.
 * Dynamic queue rank: 5; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_010_types.h"

void FUN_801dde8c(char *param_1)

{
  int iVar1;
  
  iVar1 = *(int *)(param_1 + 0x4c);
  func_0x8010995c();
  if (*param_1 == '\0') {
    FUN_801df50c(param_1);
    *(u8 *)(iVar1 + 0x52) = 0xf;
    *(u8 *)(iVar1 + 0x53) = 0xff;
  }
  return;
}
