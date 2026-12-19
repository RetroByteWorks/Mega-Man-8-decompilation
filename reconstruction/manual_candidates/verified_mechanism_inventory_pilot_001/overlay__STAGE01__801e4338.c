/* Assembly-guided manual reconstruction; byte selector and table fields. */
#include "mm8_verified_mechanism_pilot_001_types.h"

void FUN_801e4338(int param_1)
{
    u32 index;

    index = (u32)*(u8 *)(param_1 + 0x48) * 2;
    if (*(s16 *)(DAT_801e6e04 + index) < (s16)DAT_801d291a &&
        *(s16 *)(DAT_801e6e24 + index) < (s16)DAT_801d291c) {
        DAT_801d293a = *(u16 *)(DAT_801e6e44 + index);
        *(u8 *)(param_1 + 0x48) = *(u8 *)(param_1 + 0x48) + 1;
    }
}
