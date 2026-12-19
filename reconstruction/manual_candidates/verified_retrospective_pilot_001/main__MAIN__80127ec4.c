/* Assembly-guided manual reconstruction; verified retrospective pilot 001.
 * Identity: main:MAIN:0x80127ec4.
 * Mechanism: unsigned byte counter with signed halfword movement update.
 */
#include "mm8_verified_retrospective_pilot_001_types.h"

void FUN_80127ec4(s32 object)
{
    u8 counter;

    counter = (u8)(*(u8 *)(object + 0x59) + 1U);
    *(u8 *)(object + 0x59) = counter;
    if ((counter & 0x40U) == 0U) {
        if ((counter & 3U) != 0U)
            return;
        *(s16 *)(object + 0x12) = *(s16 *)(object + 0x12) + 1;
    } else {
        if ((counter & 3U) != 0U)
            return;
        *(s16 *)(object + 0x12) = *(s16 *)(object + 0x12) - 1;
    }
}
