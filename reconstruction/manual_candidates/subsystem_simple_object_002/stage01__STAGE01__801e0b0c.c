/* Assembly-guided manual reconstruction; advance a bounded stage state. */
#include "mm8_simple_object_002_types.h"

void FUN_801e0b0c(MM8StageObject *object)
{
    MM8StageObject *owner;
    u8 state;

    owner = (MM8StageObject *)object->owner_4c;
    state = owner->state_51;
    if (state != 0 && state != owner->state_53) {
        object->state_03 = 0;
        object->state_04 = 0;
        object->state_02 = (u8)(owner->state_51 - 1);
    }
}
