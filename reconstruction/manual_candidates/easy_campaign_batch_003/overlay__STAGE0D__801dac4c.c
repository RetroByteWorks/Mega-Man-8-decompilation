/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801dac4c.
 * Dynamic queue rank: 7; target instructions: 17.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_003_types.h"

void FUN_801dac4c(int param_1)

{
  char cVar1;
  int iVar2;
  
  iVar2 = *(int *)(param_1 + 0x4c);
  if ((*(char *)(iVar2 + 0x51) != '\0') && (*(char *)(iVar2 + 0x51) != *(char *)(iVar2 + 0x53))) {
    cVar1 = *(char *)(iVar2 + 0x51);
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
    *(char *)(param_1 + 2) = cVar1 + -1;
  }
  return;
}
