/* Assembly-guided manual reconstruction; signed coordinate predicate. */
#include "mm8_verified_mechanism_pilot_001_types.h"

s32 FUN_801daa74(int param_1)
{
    s32 x_origin;
    s32 y_origin;
    s32 result;

    x_origin = (s16)(DAT_801d291a - 0x80);
    if (x_origin < *(s16 *)(param_1 + 0xe)) {
        result = 0x10;
        if (*(s16 *)(param_1 + 0xe) < x_origin + 0x240) {
            y_origin = (s16)(DAT_801d291c - 0x40);
            if (y_origin < *(s16 *)(param_1 + 0x12)) {
                result = (*(s16 *)(param_1 + 0x12) < y_origin + 0x170) ? 0 : 0x80;
            } else {
                result = 0x40;
            }
        }
    } else {
        result = 0x20;
    }
    return result;
}
