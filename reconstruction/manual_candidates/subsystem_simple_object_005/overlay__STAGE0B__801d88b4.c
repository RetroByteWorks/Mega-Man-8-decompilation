/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e82b4[];
void FUN_801d88b4(MM8DispatchObject *object) { DAT_801e82b4[object->selector_03](); }
