/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE07:801dc198.
 * Dynamic queue rank: 3; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "easy_campaign_batch_010__mm8_easy_campaign_batch_010_types.h"

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801dc198(int param_1)

{
    int mm8_codegen_temp;
  func_0x80104ccc();
  mm8_codegen_temp = param_1;
  func_0x801049c0(mm8_codegen_temp);
  if ((int)*(short *)(param_1 + 0x12) < DAT_801d292a + 0x40) {
    *(short *)(param_1 + 0x12) = DAT_801d292a + 0x40;
    *(u8 *)(param_1 + 0x5f) = 0;
    *(u8 *)(param_1 + 3) = 2;
  }
  return;
}
