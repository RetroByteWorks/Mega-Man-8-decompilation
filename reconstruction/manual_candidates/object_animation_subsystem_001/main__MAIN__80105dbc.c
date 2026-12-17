/* Assembly-guided manual reconstruction; object-animation subsystem pilot 001. */
#include "mm8_object_animation_pilot_types.h"

u32 FUN_80105dbc(MM8PoolDRecord *exclude, u32 type)
{
    MM8PoolDRecord *record;
    MM8PoolDRecord *end;
    MM8PoolDRecord **output;
    u32 count;

    record = (MM8PoolDRecord *)DAT_801b1eec;
    end = (MM8PoolDRecord *)(DAT_801b1eec + 0xa00);
    output = (MM8PoolDRecord **)DAT_801b1040;
    count = 0;
    type &= 0xff;
    while (record < end) {
        if (record->active != 0 && record->data[0x05] == type && record != exclude)
            output[count++] = record;
        record += 1;
    }
    return count;
}
