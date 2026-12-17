/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE01:801e309c.
 * Dynamic queue rank: 32; target instructions: 23.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801e309c(int param_1)

{
  if ((((**(char **)(param_1 + 0x4c) != '\0') && ((*(char **)(param_1 + 0x4c))[6] == ' ')) &&
      (*(char *)(param_1 + 0x52) != '\0')) && (*(char *)(param_1 + 0x52) == '\x05')) {
    *(u8 *)(param_1 + 2) = 2;
    *(u8 *)(param_1 + 4) = 0;
    *(u8 *)(param_1 + 0x50) = 0x1e;
    *(u8 *)(param_1 + 0x52) = 0;
  }
  return;
}
