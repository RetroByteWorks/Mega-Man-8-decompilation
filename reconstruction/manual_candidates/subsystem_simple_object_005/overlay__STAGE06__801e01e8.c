/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e5aac[];
void FUN_801e01e8(MM8DispatchObject *object) { DAT_801e5aac[object->selector_03](); }
