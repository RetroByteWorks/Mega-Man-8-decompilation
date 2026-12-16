/* Assembly-guided manual reconstruction; camera-region predicate. */
#include "mm8_object_pool_types.h"

int FUN_801047c8(MM8Object *object)
{
    s16 camera_x;
    s16 camera_y;
    s16 x;
    s16 y;

    camera_x = (s16)DAT_801d291a;
    x = object->x.halves.integer;
    if (x <= camera_x - 0x38 || camera_x + 0x178 <= x)
        return 0;
    camera_y = (s16)DAT_801d291c;
    y = object->y.halves.integer;
    return camera_y - 0x38 < y && y < camera_y + 0x128;
}
