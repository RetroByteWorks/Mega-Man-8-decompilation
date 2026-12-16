/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e11d0[];
void FUN_801dd458(MM8DispatchObject *object) { DAT_801e11d0[object->selector_03](); }
