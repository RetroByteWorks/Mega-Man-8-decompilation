/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801eaa5c[];
void FUN_801e82e4(MM8DispatchObject *object) { DAT_801eaa5c[object->selector_01](); }
