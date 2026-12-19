/* Assembly-guided manual reconstruction; signed fixed-point clamp. */
#include "mm8_verified_mechanism_pilot_001_types.h"

void FUN_801d96fc(int param_1)
{
    s32 value;

    value = *(s32 *)(param_1 + 0x14);
    if (value < 0x58000) {
        if (value < -0x58000) {
            *(s32 *)(param_1 + 0x14) = -0x58000;
            *(s32 *)(param_1 + 0x1c) = 0;
        }
    } else {
        *(s32 *)(param_1 + 0x14) = 0x58000;
        *(s32 *)(param_1 + 0x1c) = 0;
    }
    if (*(s32 *)(param_1 + 0x14) != 0 && *(s32 *)(param_1 + 0x18) < -0x4ffff) {
        *(s32 *)(param_1 + 0x18) = -0x50000;
        *(s32 *)(param_1 + 0x20) = 0;
    }
}
