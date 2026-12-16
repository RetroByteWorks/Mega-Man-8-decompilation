/* Assembly-guided manual reconstruction; reset ten stage records. */
#include "mm8_object_pool_types.h"

void FUN_801041dc(void)
{
    u8 *record;
    u32 index;

    record = DAT_801c29ac;
    index = 0;
    while (index < 10) {
        *(u16 *)record = 0;
        record += 0x28;
        index += 1;
    }
}
