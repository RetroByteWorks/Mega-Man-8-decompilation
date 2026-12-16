/* Assembly-guided manual reconstruction; clear a stage object when unmasked. */
#include "mm8_simple_object_002_types.h"

void FUN_801e0428(MM8StageObject *object)
{
    if ((object->state_04 & 0x80) == 0) {
        object->state_50 = 0;
        object->state_02 = 1;
        object->state_03 = 0;
    }
}
