/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE04:801dc498.
 * Dynamic queue rank: 26; target instructions: 16.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_002_types.h"

void FUN_801dc498(int param_1)

{
  FUN_801dc730();
  FUN_801dc5c0(param_1);
  *(char *)(param_1 + 2) = *(char *)(param_1 + 2) + '\x01';
  return;
}
