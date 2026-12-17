/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE03:801ddbd0.
 * Dynamic queue rank: 1; target instructions: 17.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_003_types.h"

bool FUN_801ddbd0(int param_1,char *param_2)

{
  bool bVar1;
  
  bVar1 = false;
  if ((*param_2 != '\0') && (param_2[6] == '\x17')) {
    bVar1 = (*(u8 *)(param_1 + 7) & 0xf0) == (param_2[7] & 0xf0U);
  }
  return bVar1;
}
