/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e8d60[];
void FUN_801e6664(MM8DispatchObject *object) { DAT_801e8d60[object->selector_01](); }
