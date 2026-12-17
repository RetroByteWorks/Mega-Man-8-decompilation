/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0A:801dc7ec.
 * Dynamic queue rank: 27; target instructions: 16.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_002_types.h"

void FUN_801dc7ec(int param_1)

{
  FUN_801dca84();
  FUN_801dc914(param_1);
  *(char *)(param_1 + 2) = *(char *)(param_1 + 2) + '\x01';
  return;
}
