/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: main:MAIN:8012ad70.
 * Dynamic queue rank: 13; target instructions: 18.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_004_types.h"

bool FUN_8012ad70(int param_1)

{
  int iVar1;
  bool bVar2;
  
  bVar2 = false;
  if (*(int *)(param_1 + 0x18) < 0) {
    iVar1 = FUN_80107204((int)*(short *)(param_1 + 0xe),(int)*(short *)(param_1 + 0x12));
    bVar2 = 0xf < iVar1;
  }
  return bVar2;
}
