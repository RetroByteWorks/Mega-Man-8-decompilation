/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e72c8[];
void FUN_801e2798(MM8DispatchObject *object) { DAT_801e72c8[object->selector_03](); }
