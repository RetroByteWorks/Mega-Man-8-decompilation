/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801dc9cc.
 * Dynamic queue rank: 50; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

char * FUN_801dc9cc(int param_1,char param_2)

{
  char *pcVar1;
  char *pcVar2;
  
  pcVar2 = *(char **)(param_1 + 0x1c);
  if (*pcVar2 == '\0') {
    pcVar1 = (char *)0x0;
  }
  else {
    pcVar1 = (char *)0x0;
    if ((*(uint *)(pcVar2 + 4) & 0xffff0000) == 0x22c0000) {
      pcVar2[0x53] = param_2;
      *(u8 *)(param_1 + 0x51) = 0;
      DAT_801b29a0 = DAT_801b29a0 + -1;
      pcVar1 = pcVar2;
    }
  }
  return pcVar1;
}
