/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE04:801d9980.
 * Dynamic queue rank: 5; target instructions: 15.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_002_types.h"

void FUN_801d9980(int param_1,char param_2)

{
  char *pcVar1;
  
  pcVar1 = *(char **)(param_1 + 0x4c);
  if (((*(char *)(param_1 + 0x58) != '\0') && (*pcVar1 != '\0')) && (pcVar1[6] == '\v')) {
    pcVar1[0x54] = param_2;
  }
  return;
}
