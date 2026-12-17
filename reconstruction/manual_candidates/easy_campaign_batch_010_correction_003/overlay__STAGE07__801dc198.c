/* Assembly-guided manual reconstruction; post-call signed threshold variant.
 * Identity: overlay:STAGE07:801dc198. */
#include "mm8_easy_campaign_batch_010_correction_003_types.h"

void FUN_801dc198(int param_1)
{
  int threshold;

  func_0x80104ccc();
  func_0x801049c0(param_1);
  threshold = DAT_801d292a;
  if (*(short *)(param_1 + 0x12) < threshold + 0x40) {
    *(short *)(param_1 + 0x12) = threshold + 0x40;
    *(u8 *)(param_1 + 0x5f) = 0;
    *(u8 *)(param_1 + 3) = 2;
  }
}
