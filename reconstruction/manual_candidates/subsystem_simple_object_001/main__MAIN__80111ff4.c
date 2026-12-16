/* Assembly-guided manual reconstruction; apply the global coordinate deltas in mode 1. */
#include "mm8_simple_object_types.h"

void FUN_80111ff4(MM8Object *object)
{
    if (DAT_801d2915 == 1)
    {
        object->x.halves.integer = (u16)(object->x.halves.integer + DAT_801d293a);
        object->y.halves.integer = (u16)(object->y.halves.integer + DAT_801d293c);
    }
}
