/* Assembly-guided manual reconstruction; object-animation subsystem pilot 001. */
#include "mm8_object_animation_pilot_types.h"

u32 FUN_80105d48(MM8PoolARecord *exclude, u32 type)
{
    MM8PoolARecord *record;
    MM8PoolARecord *end;
    MM8PoolARecord **output;
    u32 count;

    record = (MM8PoolARecord *)DAT_8015b174;
    end = (MM8PoolARecord *)(DAT_8015b174 + 0x1800);
    output = (MM8PoolARecord **)DAT_801b1040;
    count = 0;
    type &= 0xff;
    while (record < end) {
        if (record->active != 0 && record->data[0x05] == type && record != exclude)
            output[count++] = record;
        record += 1;
    }
    return count;
}
