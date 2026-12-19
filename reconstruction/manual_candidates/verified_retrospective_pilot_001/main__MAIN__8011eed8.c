/* Assembly-guided manual reconstruction; verified retrospective pilot 001.
 * Identity: main:MAIN:0x8011eed8.
 * Mechanism: bounded byte table search with sentinel results.
 */
#include "mm8_verified_retrospective_pilot_001_types.h"

extern volatile u8 DAT_8016d2f0[];

u8 *FUN_8011eed8(u32 value)
{
    u8 *entry;
    u32 index;

    entry = (u8 *)DAT_8016d2f0 + 2;
    index = 0;
    while (index < 8U) {
        if (*entry == 0U)
            return entry;
        if ((u32)*entry == (value & 0xffU) + 1U)
            return (u8 *)0xffffffffU;
        index += 1U;
        entry += 1;
    }
    return (u8 *)0;
}
