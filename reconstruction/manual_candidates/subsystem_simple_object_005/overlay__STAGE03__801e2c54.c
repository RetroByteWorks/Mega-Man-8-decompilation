/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e9de8[];
void FUN_801e2c54(MM8DispatchObject *object) { DAT_801e9de8[object->selector_03](); }
