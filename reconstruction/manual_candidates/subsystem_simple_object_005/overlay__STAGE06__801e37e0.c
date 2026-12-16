/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e5c1c[];
void FUN_801e37e0(MM8DispatchObject *object) { DAT_801e5c1c[object->selector_01](); }
