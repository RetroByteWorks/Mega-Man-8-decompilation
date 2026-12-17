/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE01:801e1528.
 * Dynamic queue rank: 19; target instructions: 25.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_010_types.h"

void FUN_801e1528(u32 param_1,char *param_2,int param_3)

{
  char *pcVar1;
  char cVar2;
  
  for (; param_3 != 0; param_3 = param_3 + -1) {
    cVar2 = *param_2;
    pcVar1 = param_2 + 1;
    param_2 = param_2 + 2;
    FUN_801e13fc(param_1,0,(int)cVar2,(int)*pcVar1);
  }
  return;
}
