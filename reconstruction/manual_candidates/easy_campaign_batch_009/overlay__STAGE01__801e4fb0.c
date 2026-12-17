/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE01:801e4fb0.
 * Dynamic queue rank: 9; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_009_types.h"

void FUN_801e4fb0(int param_1)

{
  char *pcVar1;
  
  pcVar1 = *(char **)(param_1 + 0x44);
  if ((*pcVar1 == '\0') || (pcVar1[6] != '\b')) {
    func_0x80105864();
  }
  else {
    *(u32 *)(param_1 + 0xc) = *(u32 *)(pcVar1 + 0xc);
    *(u32 *)(param_1 + 0x10) = *(u32 *)(pcVar1 + 0x10);
  }
  return;
}
