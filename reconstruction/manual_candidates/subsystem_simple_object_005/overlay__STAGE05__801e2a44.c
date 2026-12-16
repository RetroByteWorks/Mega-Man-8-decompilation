/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea7dc[];
void FUN_801e2a44(MM8DispatchObject *object) { DAT_801ea7dc[object->selector_01](); }
