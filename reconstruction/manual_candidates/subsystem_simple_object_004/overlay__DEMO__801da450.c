/* Assembly-guided manual reconstruction; dispatch by the first selector. */
#include "mm8_dispatch_types.h"
void FUN_801da450(MM8DispatchObject *object) { DAT_801dc050[object->selector_01](); }
