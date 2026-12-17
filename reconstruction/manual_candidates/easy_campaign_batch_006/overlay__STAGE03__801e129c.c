/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE03:801e129c.
 * Dynamic queue rank: 6; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_006_types.h"

void FUN_801e129c(int param_1)

{
  if (*(char *)(param_1 + 0x51) == '\0') {
    if (DAT_801b29a1 == '\0') {
      *(u8 *)(param_1 + 0x51) = 1;
    }
  }
  else if (DAT_801b29a1 != '\0') {
    *(u8 *)(param_1 + 1) = 7;
    *(u8 *)(param_1 + 2) = 0;
  }
  return;
}
