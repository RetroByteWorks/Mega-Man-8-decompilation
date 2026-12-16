/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e6dec[];
void FUN_801db89c(MM8DispatchObject *object) { DAT_801e6dec[object->selector_01](); }
