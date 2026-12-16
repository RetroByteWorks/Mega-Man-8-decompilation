/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e6d34[];
void FUN_801d9a00(MM8DispatchObject *object) { DAT_801e6d34[object->selector_01](); }
