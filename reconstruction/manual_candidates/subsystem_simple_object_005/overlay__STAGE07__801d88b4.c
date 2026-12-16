/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e0838[];
void FUN_801d88b4(MM8DispatchObject *object) { DAT_801e0838[object->selector_02](); }
