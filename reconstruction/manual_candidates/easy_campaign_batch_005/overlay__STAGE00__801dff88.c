/* Assembly-guided manual reconstruction; EASY campaign batch 002.
 * Identity: overlay:STAGE00:801dff88.
 * Dynamic queue rank: 6; target instructions: 19.
 * Readable C normalized from target-guided source evidence; strict raw verification required. */
#include "mm8_easy_campaign_batch_005_types.h"

void FUN_801dff88(int param_1)

{
  if ((DAT_801b29a1 & 0x80) != 0) {
    *(u8 *)(param_1 + 0x38) = DAT_801b29a1 >> 3 & 0xf;
    FUN_801dffd4();
  }
  return;
}
