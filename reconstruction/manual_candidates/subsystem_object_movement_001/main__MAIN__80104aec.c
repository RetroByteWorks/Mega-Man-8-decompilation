/* Assembly-guided manual reconstruction; offset camera-region test. */
#include "mm8_object_types.h"

void FUN_80104aec(MM8Object *object, u32 offset)
{
    s16 left_x;
    s16 left_y;
    s16 x;
    s32 range;

    object->visible = 0;
    left_x = (s16)(DAT_801d291a - offset);
    x = object->x.halves.integer;
    range = ((s32)(s16)offset) << 1;
    if (left_x < x && x < left_x + range + 0x140) {
        left_y = (s16)(DAT_801d291c - offset);
        if (left_y < object->y.halves.integer &&
            object->y.halves.integer < left_y + range + 0x140) {
            object->visible = 1;
            FUN_80104b84(object);
        }
    }
}
