/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE00:801e2184.
 * Dynamic queue rank: 21; target instructions: 21.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

bool FUN_801e2184(int param_1,int param_2,char param_3)

{
  bool bVar1;
  
  bVar1 = false;
  if (((*(short *)(param_2 + 0x2e) < 0) && (*(char *)(param_2 + 0x31) == '\x01')) &&
     (*(char *)(param_2 + 0x30) == param_3)) {
    *(char *)(param_1 + 0x16) = *(char *)(param_1 + 0x16) + -1;
    bVar1 = *(char *)(param_1 + 0x16) == '\0';
  }
  return bVar1;
}
