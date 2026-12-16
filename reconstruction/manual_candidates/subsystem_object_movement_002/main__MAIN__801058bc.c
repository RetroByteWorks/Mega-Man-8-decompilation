/* Assembly-guided manual reconstruction; owner-aware object cleanup. */
#include "mm8_object_pool_types.h"

void FUN_801058bc(MM8Object *object)
{
    if (object->owner != (void *)0)
        ((MM8Object *)object->owner)->active = 0;
    FUN_80105864(object);
}
