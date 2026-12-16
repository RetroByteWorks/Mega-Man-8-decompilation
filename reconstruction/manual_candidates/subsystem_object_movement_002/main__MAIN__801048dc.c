/* Assembly-guided manual reconstruction; animation sequence offset. */
#include "mm8_object_pool_types.h"

void FUN_801048dc(MM8Object *object, u32 index, u32 count)
{
    const u8 *cursor;
    u32 step;
    s16 value;

    cursor = DAT_8014ff74[object->animation_group][index & 0xff];
    step = 0;
    while (step < (count & 0xff)) {
        value = *(const s16 *)cursor;
        if ((value & 0x8000) != 0)
            cursor -= value * 4;
        else
            cursor += 4;
        step += 1;
    }
    object->animation_cursor = (u32)cursor;
    object->animation_index = (u8)index;
    object->animation_frame = *(const u16 *)cursor;
    object->animation_subtimer = cursor[3];
}
