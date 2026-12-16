/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e0a24[];
void FUN_801db6c8(MM8DispatchObject *object) { DAT_801e0a24[object->selector_02](); }
