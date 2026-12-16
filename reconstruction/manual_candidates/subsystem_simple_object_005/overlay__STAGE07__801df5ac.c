/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e0c5c[];
void FUN_801df5ac(MM8DispatchObject *object) { DAT_801e0c5c[object->selector_02](); }
