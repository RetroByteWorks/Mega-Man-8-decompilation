/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e9e0c[];
void FUN_801e32bc(MM8DispatchObject *object) { DAT_801e9e0c[object->selector_03](); }
