/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0B:801e1558.
 * Dynamic queue rank: 3; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801e1558(int param_1)

{
  if (*(char *)(param_1 + 0x54) == '\0') {
    *(u8 *)(param_1 + 0x55) = 1;
  }
  if (*(char *)(param_1 + 0x55) != '\0') {
    *(u8 *)(param_1 + 0x50) = 0xf;
    *(u8 *)(param_1 + 4) = 1;
    DAT_801b29a1 = 1;
    func_0x8010544c(param_1,0x1c1);
  }
  return;
}
