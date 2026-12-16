/* Assembly-guided manual reconstruction; advance the packed object coordinates. */
#include "mm8_simple_object_types.h"

void FUN_801174d4(MM8Object *object)
{
    object->x.halves.integer = (u16)((object->x.halves.integer & 0x1ff0) + 8);
    object->y.halves.integer = (u16)((object->y.halves.integer & 0x1ff0) + 8);
}
