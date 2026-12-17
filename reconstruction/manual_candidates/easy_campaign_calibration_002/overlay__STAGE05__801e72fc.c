/* Assembly-guided manual reconstruction; EASY calibration 002.
 * Identity: overlay:STAGE05:801e72fc.
 * Evidence: 26-instruction sibling spatial predicate with the same verified
 * halfword layout as STAGE05:801e62f0.
 */
#include "mm8_easy_campaign_calibration_002_types.h"

bool FUN_801e72fc(int param_1)
{
    bool bVar1;

    bVar1 = true;
    if (((int)DAT_801d291a - 0x60 < (int)*(short *)(param_1 + 0xe)) &&
        ((int)*(short *)(param_1 + 0xe) < (int)DAT_801d291a + 0x1a0)) {
        if ((int)(short)DAT_801d291c - 0xf0 <
            (int)*(short *)(param_1 + 0x12)) {
            bVar1 = (int)*(short *)(param_1 + 0x12) <=
                    (int)(short)DAT_801d291c + 0x1e0;
        }
    }
    return bVar1;
}
