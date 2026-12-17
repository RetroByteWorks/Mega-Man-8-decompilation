/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE04:801e0fd8.
 * Dynamic queue rank: 9; target instructions: 18.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_004_types.h"

bool FUN_801e0fd8(int param_1,char param_2)

{
  bool bVar1;
  char *pcVar2;
  
  pcVar2 = *(char **)(param_1 + 0x4c);
  bVar1 = false;
  if (((pcVar2 != (char *)0x0) && (*pcVar2 != '\0')) && (pcVar2[6] == '*')) {
    bVar1 = pcVar2[7] == param_2;
  }
  return bVar1;
}
