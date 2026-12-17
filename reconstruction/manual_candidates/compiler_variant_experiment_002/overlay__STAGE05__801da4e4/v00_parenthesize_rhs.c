/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE05:801da4e4.
 * Dynamic queue rank: 20; target instructions: 21.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_007__mm8_easy_campaign_batch_007_types.h"

void FUN_801da4e4(int param_1)

{
  char *pcVar1;
  
  pcVar1 = (*(char **)(param_1 + 0x4c));
  if (((*pcVar1 != '\0') && (pcVar1[6] == '\x15')) && (pcVar1[7] == '\x04')) {
    *(ushort *)(pcVar1 + 0x2e) = (*(ushort *)(param_1 + 0x2e) & 0x7fff) + 0x1a;
  }
  return;
}
