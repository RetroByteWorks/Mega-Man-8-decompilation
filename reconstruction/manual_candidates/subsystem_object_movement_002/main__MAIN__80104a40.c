/* Assembly-guided manual reconstruction; animation completion predicate. */
#include "mm8_object_pool_types.h"

int FUN_80104a40(MM8Object *object)
{
    return object->animation_frame < 0 && object->animation_timer == 1;
}
