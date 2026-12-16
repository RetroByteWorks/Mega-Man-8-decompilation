/* Assembly-guided manual reconstruction; advance a linked stage counter. */
#include "mm8_simple_object_002_types.h"

void FUN_801dfa74(MM8StageObject *object)
{
    u8 previous;
    MM8StageObject *owner;

    owner = (MM8StageObject *)object->owner_4c;
    previous = owner->counter_5c;
    owner->counter_5c = (u8)(previous + 1);
    object->state_55 = previous;
}
