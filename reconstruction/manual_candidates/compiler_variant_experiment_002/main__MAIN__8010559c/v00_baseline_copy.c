/* Assembly-guided manual reconstruction; pool-A first-free allocator.
 * The target uses a byte-active record with a 0x60-byte stride and clears
 * byte 0x48 in the selected record. */
#include "subsystem_object_movement_002__mm8_object_pool_types.h"

MM8PoolARecord *FUN_8010559c(void)
{
    MM8PoolARecord *record;
    MM8PoolARecord *end;

    record = (MM8PoolARecord *)DAT_8015b174;
    end = (MM8PoolARecord *)(DAT_8015b174 + 0x1800);
    while (record < end) {
        if (record->active == 0) {
            record->data[0x47] = 0;
            return record;
        }
        record += 1;
    }
    return (MM8PoolARecord *)0;
}
