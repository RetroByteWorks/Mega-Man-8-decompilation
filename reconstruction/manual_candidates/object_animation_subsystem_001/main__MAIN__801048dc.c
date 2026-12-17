/* Assembly-guided manual reconstruction; object-animation subsystem pilot 001. */
#include "mm8_object_animation_pilot_types.h"

void FUN_801048dc(MM8Object *object, u32 index, u32 count)
{
    MM8AnimationRecord *cursor;
    u32 step;
    s16 value;

    cursor = (MM8AnimationRecord *)DAT_8014ff74[object->animation_group][index & 0xff];
    step = 0;
    while (step < (count & 0xff)) {
        value = cursor->frame;
        if ((value & 0x8000) != 0)
            cursor -= value;
        else
            cursor += 1;
        step += 1;
    }
    object->animation_cursor = (u32)cursor;
    object->animation_index = (u8)index;
    object->animation_frame = cursor->frame;
    object->animation_subtimer = cursor->phase;
}
