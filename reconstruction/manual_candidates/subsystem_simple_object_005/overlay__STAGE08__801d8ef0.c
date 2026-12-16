/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e0fb4[];
void FUN_801d8ef0(MM8DispatchObject *object) { DAT_801e0fb4[object->selector_02](); }
