/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e9ed8[];
void FUN_801e53ec(MM8DispatchObject *object) { DAT_801e9ed8[object->selector_01](); }
