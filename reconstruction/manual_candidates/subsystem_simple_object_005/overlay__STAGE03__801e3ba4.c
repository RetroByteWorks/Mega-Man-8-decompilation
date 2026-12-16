/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e9e3c[];
void FUN_801e3ba4(MM8DispatchObject *object) { DAT_801e9e3c[object->selector_01](); }
