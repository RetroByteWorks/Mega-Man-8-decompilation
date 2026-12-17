/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0A:801df4ac.
 * Dynamic queue rank: 48; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

bool FUN_801df4ac(int param_1)

{
  uint uVar1;
  char *pcVar2;
  uint uVar3;
  
  uVar3 = 0;
  uVar1 = 0;
  pcVar2 = (char *)(param_1 + 0x54);
  do {
    uVar3 = uVar3 & 0xff;
    if (*pcVar2 == -1) {
      uVar3 = uVar3 | 1 << (uVar1 & 0x1f);
    }
    uVar1 = uVar1 + 1;
    pcVar2 = pcVar2 + 1;
  } while ((int)uVar1 < 4);
  return (uVar3 & 0xff | *(u8 *)(param_1 + 0x52) & 0xf) == 0xf;
}
