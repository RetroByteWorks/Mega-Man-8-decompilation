/* Assembly-guided manual reconstruction; pool-C first-free allocator. */
#include "mm8_object_pool_types.h"

MM8CompactRecord *FUN_801056b4(void)
{
    MM8CompactRecord *record;
    MM8CompactRecord *end;

    record = (MM8CompactRecord *)DAT_801d184c;
    end = (MM8CompactRecord *)(DAT_801d184c + 0x1000);
    while (record < end) {
        if (record->active == 0)
            return record;
        record += 1;
    }
    return (MM8CompactRecord *)0;
}
