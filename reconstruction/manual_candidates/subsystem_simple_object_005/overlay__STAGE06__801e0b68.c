/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e5ae8[];
void FUN_801e0b68(MM8DispatchObject *object) { DAT_801e5ae8[object->selector_03](); }
