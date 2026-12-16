/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e723c[];
void FUN_801e1094(MM8DispatchObject *object) { DAT_801e723c[object->selector_01](); }
