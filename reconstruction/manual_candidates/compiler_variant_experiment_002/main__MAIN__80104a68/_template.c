/* Assembly-guided manual reconstruction; camera-region visibility test. */
#include "subsystem_object_movement_001__mm8_object_types.h"

void FUN_80104a68(MM8Object *object)
{
    s16 left_x;
    s16 left_y;
    s16 x;
    s16 y;

    object->visible = 0;
    left_x = (s16)(DAT_801d291a - 0x20);
    x = object->x.halves.integer;
    if (left_x < x && x < left_x + 0x180) {
        left_y = (s16)(DAT_801d291c - 0x20);
        y = object->y.halves.integer;
        if (left_y < y && y < left_y + 0x180) {
            object->visible = 1;
            FUN_80104b84(object);
        }
    }
}
