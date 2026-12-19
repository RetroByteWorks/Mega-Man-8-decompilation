/* Assembly-guided manual reconstruction; verified retrospective pilot 001.
 * Identity: main:MAIN:0x801055e4.
 * Mechanism: fixed-stride object pool scan and byte clear.
 */
#include "mm8_verified_retrospective_pilot_001_types.h"

extern volatile u8 DAT_8015c974[];

u8 *FUN_801055e4(u8 *record)
{
    u8 *end;

    end = (u8 *)DAT_8015c974;
    while (record < end) {
        if (*record == 0U)
            break;
        record += 0x60;
    }
    if (record >= end)
        return (u8 *)0;
    record[0x48] = 0;
    return record;
}
