/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE08:801de95c.
 * Dynamic queue rank: 11; target instructions: 17.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_003_types.h"

void FUN_801de95c(int param_1)

{
  *(u8 *)(param_1 + 0x50) = 0x14;
  FUN_801de8c4(param_1,0x380);
  *(char *)(param_1 + 0x24) = *(char *)(param_1 + 0x24) + '\x04';
  return;
}
