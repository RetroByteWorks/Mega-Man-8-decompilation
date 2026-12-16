/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e5c34[];
void FUN_801e3acc(MM8DispatchObject *object) { DAT_801e5c34[object->selector_01](); }
