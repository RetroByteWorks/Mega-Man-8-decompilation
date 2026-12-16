/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e7424[];
void FUN_801e3a10(MM8DispatchObject *object) { DAT_801e7424[object->selector_02](); }
