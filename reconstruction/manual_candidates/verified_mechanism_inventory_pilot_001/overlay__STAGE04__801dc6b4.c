/* Assembly-guided manual reconstruction; byte countdown state transition. */
#include "mm8_verified_mechanism_pilot_001_types.h"

s32 FUN_801dc6b4(int param_1)
{
    u8 remaining;

    if (*(u8 *)(param_1 + 0x53) == 0 || *(u8 *)(param_1 + 0x50) == 0) {
        return 0;
    }
    remaining = *(u8 *)(param_1 + 0x50) - 1;
    *(u8 *)(param_1 + 0x50) = remaining;
    if (remaining != 0) {
        return 0;
    }
    *(u8 *)(param_1 + 1) = 3;
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 0x50) = DAT_801e6e3a[(u32)*(u8 *)(param_1 + 7) * 6];
    return 1;
}
