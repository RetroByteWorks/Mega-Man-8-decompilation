/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE05:801e8298.
 * Dynamic queue rank: 4; target instructions: 19.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_005_types.h"

bool FUN_801e8298(int param_1,char *param_2)

{
  bool bVar1;
  
  bVar1 = false;
  if (((param_2 != (char *)0x0) && (*param_2 != '\0')) &&
     (*(char *)(param_1 + 0x39) == param_2[0x27])) {
    bVar1 = *(char *)(param_1 + 0x3a) == param_2[7];
  }
  return bVar1;
}
