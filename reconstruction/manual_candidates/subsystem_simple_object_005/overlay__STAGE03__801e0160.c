/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e9cb8[];
void FUN_801e0160(MM8DispatchObject *object) { DAT_801e9cb8[object->selector_03](); }
