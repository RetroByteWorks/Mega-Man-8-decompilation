/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0B:801dbb98.
 * Dynamic queue rank: 23; target instructions: 16.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_002_types.h"

void FUN_801dbb98(int param_1)

{
  int iVar1;
  int iVar2;
  
  iVar1 = FUN_801dbb1c();
  iVar2 = *(int *)(param_1 + 0x54);
  *(int *)(param_1 + 0x54) = iVar1;
  *(int *)(param_1 + 0x10) = (iVar1 - iVar2) + *(int *)(param_1 + 0x10);
  return;
}
