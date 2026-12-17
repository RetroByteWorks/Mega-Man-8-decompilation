/* Assembly-guided manual reconstruction; pool-B first-free allocator.
 * The target uses a byte-active 0x60-byte record and clears its word at
 * offset 0x38 on allocation. */
#include "subsystem_object_movement_002__mm8_object_pool_types.h"

MM8PoolBRecord *FUN_80105628(void)
{
    MM8PoolBRecord *record;
    MM8PoolBRecord *end;

    record = (MM8PoolBRecord *)DAT_801b12ac;
    end = (MM8PoolBRecord *)(DAT_801b12ac + 0xc00);
    while (record < end) {
        if (record->object.active == 0) {
            record->allocator_word_38 = 0;
            return record;
        }
        record += 1;
    }
    return (MM8PoolBRecord *)0;
}
