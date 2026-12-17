/* Assembly-guided manual reconstruction; EASY calibration 003.
 * Identity: overlay:STAGE01:801e6294.
 * Evidence: 28-instruction no-call signed-coordinate table lookup with
 * explicit nibble rounding and verified table-base relocations.
 */
#include "mm8_easy_campaign_calibration_003_types.h"

int FUN_801e6294(int param_1, int param_2)
{
    uint uVar1;
    uint uVar2;
    uint uVar3;
    uint uVar4;

    uVar2 = (uint)((param_1 << 0x10) >> 0x14);
    uVar4 = (uint)((param_2 << 0x10) >> 0x14);
    uVar3 = uVar2;
    if ((int)uVar2 < 0) {
        uVar3 = uVar2 + 0xf;
    }
    uVar1 = uVar4;
    if ((int)uVar4 < 0) {
        uVar1 = uVar4 + 0xf;
    }
    return (uint)(&DAT_8016eff4)[((int)uVar1 >> 4) * 0x20 +
                                  ((int)uVar3 >> 4)] * 0x200 +
           ((uVar4 & 0xf) * 0x10 + (uVar2 & 0xf)) * 2 +
           (int)(u32)&DAT_80171c3c;
}
