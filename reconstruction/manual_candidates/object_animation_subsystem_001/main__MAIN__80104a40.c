/* Assembly-guided manual reconstruction; object-animation subsystem pilot 001. */
#include "mm8_object_animation_pilot_types.h"

int FUN_80104a40(MM8Object *object)
{
    return object->animation_frame < 0 && object->animation_timer == 1;
}
