/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE03:801e8464.
 * Dynamic queue rank: 37; target instructions: 22.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_007_types.h"

char * FUN_801e8464(int param_1)

{
  char *pcVar1;
  char *pcVar2;
  
  pcVar2 = *(char **)(param_1 + 0x1c);
  if (*pcVar2 == '\0') {
    pcVar1 = (char *)0x0;
  }
  else {
    pcVar1 = (char *)0x0;
    if ((*(uint *)(pcVar2 + 4) & 0xf0ff0000) == 0x130000) {
      *(u32 *)(param_1 + 0xc) = *(u32 *)(pcVar2 + 0xc);
      *(u32 *)(param_1 + 0x10) = *(u32 *)(pcVar2 + 0x10);
      pcVar1 = pcVar2;
    }
  }
  return pcVar1;
}
