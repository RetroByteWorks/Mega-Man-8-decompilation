/* Assembly-guided manual reconstruction; reverse velocity at a threshold. */
#include "mm8_simple_object_002_types.h"

void FUN_801da2ac(MM8StageObject *object)
{
    s32 threshold;

    threshold = *(s32 *)DAT_801ea304;
    if (threshold < object->value_18 || object->value_18 < -threshold)
        object->value_18 = -object->value_18;
}
