/* Assembly-guided manual reconstruction; test an owner descriptor state. */
#include "mm8_simple_object_002_types.h"

u32 FUN_801d9b14(MM8StageObject *object)
{
    MM8StageObject *owner;
    u32 tag;

    owner = (MM8StageObject *)object->owner_4c;
    if (owner->state_02 == 0)
        return 0;
    tag = *(u32 *)((u8 *)owner + 4);
    if ((tag & 0x000fffff) != 0x00029)
        return 0;
    return owner->state_51 != 0;
}
