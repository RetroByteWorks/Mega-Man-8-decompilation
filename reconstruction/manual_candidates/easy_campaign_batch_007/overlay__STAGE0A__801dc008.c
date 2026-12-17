/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0A:801dc008.
 * Dynamic queue rank: 30; target instructions: 21.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

bool FUN_801dc008(int param_1)

{
  bool bVar1;
  int iVar2;
  
  iVar2 = func_0x801047c8();
  if ((iVar2 == 0) || (bVar1 = true, (DAT_801b2960 & 8) == 0)) {
    bVar1 = *(char *)(param_1 + 0x51) != '\0';
  }
  return bVar1;
}
