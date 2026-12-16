/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e5c78[];
void FUN_801e4490(MM8DispatchObject *object) { DAT_801e5c78[object->selector_07](); }
