/* Assembly-guided manual reconstruction; animation sequence selection. */
#include "mm8_object_types.h"

void FUN_8010488c(MM8Object *object, u32 frame)
{
    const u8 *sequence;
    sequence = DAT_8014ff74[object->animation_group][frame & 0xff];
    object->animation_index = (u8)frame;
    object->animation_cursor = (u32)sequence;
    object->animation_frame = *(const u16 *)sequence;
    object->animation_timer = sequence[2];
    object->animation_subtimer = sequence[3];
}
