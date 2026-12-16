/* Assembly-guided manual reconstruction; pool-E first-free allocator. */
#include "mm8_object_pool_types.h"

MM8CompactRecord *FUN_80105770(void)
{
    MM8CompactRecord *record;
    MM8CompactRecord *end;

    record = (MM8CompactRecord *)DAT_801cf848;
    end = (MM8CompactRecord *)(DAT_801cf848 + 0x2000);
    while (record < end) {
        if (record->active == 0)
            return record;
        record += 1;
    }
    return (MM8CompactRecord *)0;
}
