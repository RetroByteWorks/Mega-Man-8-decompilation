/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e74e0[];
void FUN_801e5f04(MM8DispatchObject *object) { DAT_801e74e0[object->selector_01](); }
