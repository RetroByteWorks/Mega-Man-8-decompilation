/* Assembly-guided manual reconstruction; write one indexed table slot and clear its pair. */
#include "mm8_simple_object_types.h"

void FUN_80103d34(MM8IndexRecord *object, s16 value)
{
    u32 index;
    u16 *slot;

    index = (u32)object->column_11 * 0x28 + (u32)object->row_10 * 2;
    slot = (u16 *)(DAT_801c29ac + index);
    *slot = (u16)value;
    if (object->row_10 < 0x14)
        slot[1] = 0;
}
