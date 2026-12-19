/* Assembly-guided manual reconstruction; verified retrospective pilot 001.
 * Identity: overlay:STAGE05:0x801dfb48.
 * Mechanism: signed halfword difference mapped to a compact state value.
 */
#include "mm8_verified_retrospective_pilot_001_types.h"

s32 FUN_801dfb48(s32 object)
{
    s32 difference;
    s32 result;

    difference = (s32)((((u32)*(u16 *)(object + 0x12) -
                         (u32)*(u16 *)(object + 0x52)) + 0x10U) << 16) >> 16;
    result = 3;
    if (difference >= 0) {
        if (difference == 0)
            result = 1;
        else if (difference == 0x20)
            result = 2;
        else
            result = (difference < 0x21) ? 0 : 4;
    }
    return result;
}
