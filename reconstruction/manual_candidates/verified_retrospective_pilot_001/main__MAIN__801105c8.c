/* Assembly-guided manual reconstruction; verified retrospective pilot 001.
 * Identity: main:MAIN:0x801105c8.
 * Mechanism: byte counter increment, optional extra step, and clamp.
 */
#include "mm8_verified_retrospective_pilot_001_types.h"

extern volatile u8 DAT_801c3346;
extern volatile u8 DAT_801388f4;

void FUN_801105c8(s32 object)
{
    u8 old_value;
    u8 value;

    old_value = *(u8 *)(object + 0x6a);
    if (old_value != 0xffU) {
        value = (u8)(old_value + 1U);
        *(u8 *)(object + 0x6a) = value;
        if (DAT_801c3346 != 0U) {
            value = (u8)(old_value + 2U);
            *(u8 *)(object + 0x6a) = value;
        }
        if (value >= DAT_801388f4)
            *(u8 *)(object + 0x6a) = 0xffU;
    }
}
