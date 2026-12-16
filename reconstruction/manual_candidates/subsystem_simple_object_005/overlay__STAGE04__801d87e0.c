/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e6cb4[];
void FUN_801d87e0(MM8DispatchObject *object) { DAT_801e6cb4[object->selector_03](); }
