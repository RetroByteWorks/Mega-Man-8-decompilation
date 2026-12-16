/* Assembly-guided manual reconstruction; initialize the stage callback state. */
#include "mm8_simple_object_002_types.h"

void FUN_801df14c(MM8StageObject *object)
{
    if (object->state_51 != 0) {
        object->callback_3c = (void *)DAT_801f82e4;
        object->state_44 = 10;
        object->state_02 = 6;
        object->state_03 = 0;
        object->state_04 = 0;
        object->state_43 = 1;
    }
}
