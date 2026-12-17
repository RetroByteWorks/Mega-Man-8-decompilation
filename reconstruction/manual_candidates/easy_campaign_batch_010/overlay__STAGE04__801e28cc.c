/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE04:801e28cc.
 * Dynamic queue rank: 10; target instructions: 24.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_010_types.h"

void FUN_801e28cc(int param_1)

{
  func_0x80104ccc();
  func_0x80106214(param_1);
  if ((*(u8 *)(param_1 + 0x33) & 0x30) != 0) {
    *(u8 *)(param_1 + 0x25) = *(u8 *)(param_1 + 0x25) ^ 0x40;
    func_0x8010488c(param_1,8);
    *(u8 *)(param_1 + 3) = 2;
  }
  return;
}
