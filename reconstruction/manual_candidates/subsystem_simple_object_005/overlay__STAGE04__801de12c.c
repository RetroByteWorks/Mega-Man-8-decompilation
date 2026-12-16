/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e70a4[];
void FUN_801de12c(MM8DispatchObject *object) { DAT_801e70a4[object->selector_01](); }
