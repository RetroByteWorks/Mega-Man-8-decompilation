/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e73f8[];
void FUN_801e3714(MM8DispatchObject *object) { DAT_801e73f8[object->selector_01](); }
