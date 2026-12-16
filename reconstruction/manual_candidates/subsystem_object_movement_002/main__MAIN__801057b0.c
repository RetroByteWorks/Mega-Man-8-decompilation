/* Assembly-guided manual reconstruction; advance through active pool-C records. */
#include "mm8_object_pool_types.h"

MM8CompactRecord *FUN_801057b0(MM8CompactRecord *record)
{
    MM8CompactRecord *end;

    end = (MM8CompactRecord *)(DAT_801d1848 + 0x1000);
    while (record < end) {
        if (record->active != 0)
            return record;
        record += 1;
    }
    return (MM8CompactRecord *)0;
}
