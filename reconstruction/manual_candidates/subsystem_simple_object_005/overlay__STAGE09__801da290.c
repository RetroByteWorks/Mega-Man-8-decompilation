/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801dbaa4[];
void FUN_801da290(MM8DispatchObject *object) { DAT_801dbaa4[object->selector_03](); }
