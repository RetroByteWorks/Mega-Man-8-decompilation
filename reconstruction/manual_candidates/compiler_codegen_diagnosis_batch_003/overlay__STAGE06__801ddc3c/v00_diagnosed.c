/* Diagnosis-driven pilot; original source preserved. */
/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE06:801ddc3c.
 * Dynamic queue rank: 2; target instructions: 17.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_003__mm8_easy_campaign_batch_003_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

int FUN_801ddc3c(int param_1)

{
  int iVar1;
  
  if ((*(u8 *)(param_1 + 0x25) & 0x40) == 0) {
    iVar1 = DAT_801d2928 + 0x10;
  }
  else {
    iVar1 = DAT_801d2928 + 0x130;
  }
  return iVar1 * 0x10000 - *(int *)(param_1 + 0xc);
}
