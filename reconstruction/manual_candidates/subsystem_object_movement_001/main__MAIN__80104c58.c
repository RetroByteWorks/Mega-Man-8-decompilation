/* Assembly-guided manual reconstruction; shared object physics update. */
#include "mm8_object_types.h"

void FUN_80104c58(MM8Object *object)
{
    object->x_velocity += object->x_acceleration;
    object->y_velocity -= object->y_acceleration;
    object->x.raw += object->x_velocity;
    object->y.raw -= object->y_velocity;
}
