/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e9f5c[];
void FUN_801e7110(MM8DispatchObject *object) { DAT_801e9f5c[object->selector_01](); }
