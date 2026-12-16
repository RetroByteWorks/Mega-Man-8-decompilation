/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea6f8[];
void FUN_801e0c6c(MM8DispatchObject *object) { DAT_801ea6f8[object->selector_01](); }
