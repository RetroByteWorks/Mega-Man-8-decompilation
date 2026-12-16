/* Assembly-guided manual reconstruction; transition mode 0x13 to state 4. */
#include "mm8_simple_object_types.h"

void FUN_80133200(MM8ModeRecord *object)
{
    if (object->mode_15 == 0x13)
    {
        object->state_01 = 4;
        object->state_02 = 0;
    }
}
