/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: main:MAIN:80123120.
 * Dynamic queue rank: 18; target instructions: 17.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_003__mm8_easy_campaign_batch_003_types.h"

void FUN_80123120(int param_1)

{
  FUN_80106214();
  if ((*(u8 *)(param_1 + 0x33) & 0x80) == 0) {
    *(u8 *)(param_1 + 1) = 7;
    *(u8 *)(param_1 + 2) = 0;
  }
  return;
}
