/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e58c4[];
void FUN_801dd194(MM8DispatchObject *object) { DAT_801e58c4[object->selector_03](); }
