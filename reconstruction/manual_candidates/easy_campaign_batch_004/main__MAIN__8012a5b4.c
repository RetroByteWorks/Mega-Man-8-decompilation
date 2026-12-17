/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: main:MAIN:8012a5b4.
 * Dynamic queue rank: 14; target instructions: 18.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_004_types.h"

bool FUN_8012a5b4(int param_1)

{
  u8 bVar1;
  bool bVar2;
  
  bVar2 = false;
  if (*(int *)(param_1 + 0x18) < 1) {
    bVar1 = FUN_80107204((int)*(short *)(param_1 + 0xe),(int)*(short *)(param_1 + 0x12));
    bVar2 = 0xf < bVar1;
  }
  return bVar2;
}
