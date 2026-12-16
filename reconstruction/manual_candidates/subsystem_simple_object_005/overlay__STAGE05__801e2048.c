/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea768[];
void FUN_801e2048(MM8DispatchObject *object) { DAT_801ea768[object->selector_03](); }
