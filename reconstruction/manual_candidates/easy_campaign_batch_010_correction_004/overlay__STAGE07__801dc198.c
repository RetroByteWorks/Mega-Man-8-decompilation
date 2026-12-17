/* Assembly-guided manual reconstruction; typed object-pointer variant.
 * Identity: overlay:STAGE07:801dc198. */
#include "mm8_easy_campaign_batch_010_correction_004_types.h"

void FUN_801dc198(u8 *param_1)
{
  func_0x80104ccc();
  func_0x801049c0(param_1);
  if (*(short *)(param_1 + 0x12) < DAT_801d292a + 0x40) {
    *(short *)(param_1 + 0x12) = DAT_801d292a + 0x40;
    *(u8 *)(param_1 + 0x5f) = 0;
    *(u8 *)(param_1 + 3) = 2;
  }
}
