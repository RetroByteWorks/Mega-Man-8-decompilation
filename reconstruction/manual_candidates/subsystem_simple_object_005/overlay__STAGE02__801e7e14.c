/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e8db0[];
void FUN_801e7e14(MM8DispatchObject *object) { DAT_801e8db0[object->selector_01](); }
