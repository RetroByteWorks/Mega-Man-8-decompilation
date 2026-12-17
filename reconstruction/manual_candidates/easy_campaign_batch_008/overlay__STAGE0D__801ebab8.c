/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE0D:801ebab8.
 * Dynamic queue rank: 47; target instructions: 23.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_008_types.h"

void FUN_801ebab8(int param_1)

{
  func_0x801049c0();
  func_0x80104ccc(param_1);
  if (*(int *)(param_1 + 0x18) < 0) {
    *(u8 *)(param_1 + 0x53) = 0;
    *(u8 *)(param_1 + 4) = 0;
    *(char *)(param_1 + 3) = *(char *)(param_1 + 3) + '\x01';
  }
  func_0x80106214(param_1);
  return;
}
