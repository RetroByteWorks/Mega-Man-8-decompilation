/* Assembly-guided manual reconstruction; EASY calibration 003.
 * Identity: overlay:STAGE00:801dc7e4.
 * Evidence: 26-instruction no-call movement-table helper with signed byte
 * table entries and verified object/global offsets.
 */
#include "mm8_easy_campaign_calibration_003_types.h"

void FUN_801dc7e4(int param_1, int param_2)
{
    short sVar1;

    sVar1 = -(short)(s8)(&DAT_801e268c)[param_2 * 2];
    if ((*(byte *)(param_1 + 0x25) & 0x40) == 0) {
        sVar1 = (short)(s8)(&DAT_801e268c)[param_2 * 2];
    }
    DAT_8015e24a = *(short *)(param_1 + 0xe) + sVar1;
    DAT_8015e24e = (short)(s8)(&DAT_801e268c)[param_2 * 2 + 1] +
                   *(u16 *)(*(int *)(param_1 + 0x54) + 0x12);
}
