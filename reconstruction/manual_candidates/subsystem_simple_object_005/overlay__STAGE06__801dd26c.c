/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e58d4[];
void FUN_801dd26c(MM8DispatchObject *object) { DAT_801e58d4[object->selector_03](); }
