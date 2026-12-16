/* Assembly-guided manual reconstruction; pool-D first-free allocator. */
#include "mm8_object_pool_types.h"

MM8PoolDRecord *FUN_801056f4(void)
{
    MM8PoolDRecord *record;
    MM8PoolDRecord *end;

    record = (MM8PoolDRecord *)DAT_801b1eec;
    end = (MM8PoolDRecord *)(DAT_801b1eec + 0xa00);
    while (record < end) {
        if (record->active == 0)
            return record;
        record += 1;
    }
    return (MM8PoolDRecord *)0;
}
