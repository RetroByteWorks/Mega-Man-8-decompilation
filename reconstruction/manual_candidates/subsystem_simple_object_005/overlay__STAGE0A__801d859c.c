/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e1b24[];
void FUN_801d859c(MM8DispatchObject *object) { DAT_801e1b24[object->selector_01](); }
