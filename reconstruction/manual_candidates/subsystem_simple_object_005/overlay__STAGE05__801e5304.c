/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea8f4[];
void FUN_801e5304(MM8DispatchObject *object) { DAT_801ea8f4[object->selector_01](); }
