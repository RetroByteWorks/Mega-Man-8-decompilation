/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e0a14[];
void FUN_801db5c8(MM8DispatchObject *object) { DAT_801e0a14[object->selector_01](); }
