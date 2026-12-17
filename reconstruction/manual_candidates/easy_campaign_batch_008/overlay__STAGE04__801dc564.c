/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE04:801dc564.
 * Dynamic queue rank: 35; target instructions: 23.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

u32 FUN_801dc564(int param_1)

{
  char cVar1;
  u32 uVar2;
  
  cVar1 = FUN_801dc5c0();
  uVar2 = 0;
  if ((cVar1 == '\x03') && (uVar2 = 0, DAT_80158f5c == '\v')) {
    uVar2 = 1;
    *(u8 *)(param_1 + 1) = 2;
    *(u8 *)(param_1 + 2) = 0;
  }
  return uVar2;
}
