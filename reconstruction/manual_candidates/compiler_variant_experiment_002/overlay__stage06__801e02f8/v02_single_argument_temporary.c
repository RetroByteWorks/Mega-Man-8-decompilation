/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE06:801e02f8.
 * Dynamic queue rank: 15; target instructions: 20.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_007__mm8_easy_campaign_batch_007_types.h"

void FUN_801e02f8(int param_1)

{
    int mm8_codegen_temp;
  func_0x80104d18();
  mm8_codegen_temp = param_1;
  func_0x801049c0(mm8_codegen_temp);
  if (*(char *)(param_1 + 0x32) == '\x02') {
    *(u32 *)(param_1 + 0x18) = 0xfff60000;
    *(char *)(param_1 + 3) = *(char *)(param_1 + 3) + '\x01';
  }
  return;
}
