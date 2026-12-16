/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e8a84[];
void FUN_801e54ac(MM8DispatchObject *object) { DAT_801e8a84[object->selector_01](); }
