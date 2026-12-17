/* Assembly-guided manual reconstruction; EASY calibration 002.
 * Identity: overlay:STAGE05:801e62f0.
 * Evidence: 26-instruction no-call spatial predicate with signed object
 * coordinates and a halfword camera/global layout.
 */
#include "mm8_easy_campaign_calibration_002_types.h"

bool FUN_801e62f0(int param_1)
{
    bool bVar1;

    bVar1 = true;
    if (((int)DAT_801d291a - 0x40 < (int)*(short *)(param_1 + 0xe)) &&
        ((int)*(short *)(param_1 + 0xe) < (int)DAT_801d291a + 0x180)) {
        if ((int)(short)DAT_801d291c - 0x1e0 <
            (int)*(short *)(param_1 + 0x12)) {
            bVar1 = (int)*(short *)(param_1 + 0x12) <=
                    (int)(short)DAT_801d291c + 0x2d0;
        }
    }
    return bVar1;
}
