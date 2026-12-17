/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: main:MAIN:801256e8.
 * Dynamic queue rank: 17; target instructions: 17.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_003__mm8_easy_campaign_batch_003_types.h"

void FUN_801256e8(int param_1)

{
  char cVar1;
  
  cVar1 = (*(char *)(param_1 + 0x50) + -1);
  *(char *)(param_1 + 0x50) = cVar1;
  if (cVar1 == '\0') {
    *(u8 *)(param_1 + 2) = 1;
    *(u8 *)(param_1 + 0x31) = 1;
  }
  FUN_80104c34();
  return;
}
