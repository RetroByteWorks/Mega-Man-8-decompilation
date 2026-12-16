/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e1198[];
void FUN_801dca98(MM8DispatchObject *object) { DAT_801e1198[object->selector_03](); }
