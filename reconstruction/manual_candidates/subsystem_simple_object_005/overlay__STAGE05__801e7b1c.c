/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801eaa30[];
void FUN_801e7b1c(MM8DispatchObject *object) { DAT_801eaa30[object->selector_01](); }
