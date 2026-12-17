/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE06:801d90dc.
 * Dynamic queue rank: 14; target instructions: 25.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_010_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

bool FUN_801d90dc(int param_1,short param_2)

{
  short sVar1;
  
  if (*(char *)(param_1 + 0x25) == '\0') {
    sVar1 = *(short *)(param_1 + 0xe) - DAT_8015e24a;
  }
  else {
    sVar1 = DAT_8015e24a - *(short *)(param_1 + 0xe);
  }
  return -1 < sVar1 && sVar1 <= param_2;
}
