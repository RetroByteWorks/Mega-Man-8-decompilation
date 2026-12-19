/* Assembly-guided manual reconstruction; verified retrospective pilot 001.
 * Identity: main:MAIN:0x80113dfc.
 * Mechanism: fixed-stride byte pool scan with null result.
 */
#include "mm8_verified_retrospective_pilot_001_types.h"

extern volatile u8 DAT_8015604c[];

u8 *FUN_80113dfc(void)
{
    u8 *record;
    u8 *end;

    record = (u8 *)DAT_8015604c;
    end = record + 0xfc0;
    while (record < end) {
        if (*record == 0U)
            return record;
        record += 0x40;
    }
    return (u8 *)0;
}
