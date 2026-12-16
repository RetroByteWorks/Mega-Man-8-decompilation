/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e58e4[];
void FUN_801dd708(MM8DispatchObject *object) { DAT_801e58e4[object->selector_02](); }
