/* Assembly-guided manual reconstruction; shared object motion update. */
#include "mm8_object_types.h"

void FUN_80104c34(MM8Object *object)
{
    object->x.raw += object->x_velocity;
    object->y.raw -= object->y_velocity;
}
