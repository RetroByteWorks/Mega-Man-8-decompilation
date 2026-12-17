/* Assembly-guided manual reconstruction; object-animation subsystem pilot 001. */
#include "mm8_object_animation_pilot_types.h"

u32 FUN_80105c60(MM8PoolBRecord *exclude, u32 type)
{
    MM8PoolBRecord *record;
    MM8PoolBRecord *end;
    MM8PoolBRecord **output;
    u32 count;

    record = (MM8PoolBRecord *)DAT_801b12ac;
    end = (MM8PoolBRecord *)(DAT_801b12ac + 0xc00);
    output = (MM8PoolBRecord **)DAT_801b1040;
    count = 0;
    type &= 0xff;
    while (record < end) {
        if (record->object.active != 0 && record->object.type == type && record != exclude)
            output[count++] = record;
        record += 1;
    }
    return count;
}
