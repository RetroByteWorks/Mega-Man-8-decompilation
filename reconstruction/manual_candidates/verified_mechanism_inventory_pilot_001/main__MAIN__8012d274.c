/* Assembly-guided manual reconstruction; independent signed window predicate. */
#include "mm8_verified_mechanism_pilot_001_types.h"

int FUN_8012d274(int param_1, u32 param_2, u32 param_3)
{
    s32 x;
    s32 y;
    u32 width;
    u32 height;

    width = param_2 & 0xff;
    height = param_3 & 0xff;
    x = *(s16 *)(param_1 + 0xe);
    if ((s32)(s16)DAT_801d291a - (s32)width < x &&
        x < (s32)(s16)DAT_801d291a + width + 0x140) {
        y = *(s16 *)(param_1 + 0x12);
        if ((s32)(s16)DAT_801d291c - (s32)height < y) {
            return y < (s32)(s16)DAT_801d291c + height + 0xf0;
        }
    }
    return 0;
}
