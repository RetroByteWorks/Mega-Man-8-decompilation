/* Assembly-guided manual reconstruction; animation sequence advance. */
#include "mm8_object_types.h"

void FUN_801049c0(MM8Object *object)
{
    const u8 *cursor;
    const u8 *next;

    object->animation_timer -= 1;
    if (object->animation_timer == 0) {
        cursor = (const u8 *)object->animation_cursor;
        next = cursor + 4;
        if ((object->animation_frame & 0x8000) != 0)
            next -= *(const s16 *)(cursor + 4) * 4;
        object->animation_cursor = (u32)next;
        object->animation_frame = *(const u16 *)next;
        object->animation_timer = next[2];
        object->animation_subtimer = next[3];
    }
}
