/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: main:MAIN:80102518.
 * Dynamic queue rank: 11; target instructions: 18.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_004_types.h"

void FUN_80102518(int param_1)

{
  *(u16 *)(param_1 + 10) = *(u16 *)(param_1 + 6);
  *(u16 *)(param_1 + 0xc) = *(u16 *)(param_1 + 8);
  PTR_LAB_801382d8[*(u8 *)(param_1 + 1)]();
  return;
}
