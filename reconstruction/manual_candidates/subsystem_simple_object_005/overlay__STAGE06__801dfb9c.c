/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e5a74[];
void FUN_801dfb9c(MM8DispatchObject *object) { DAT_801e5a74[object->selector_07](); }
