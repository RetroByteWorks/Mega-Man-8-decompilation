/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801dbac0[];
void FUN_801da6f0(MM8DispatchObject *object) { DAT_801dbac0[object->selector_02](); }
