/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea874[];
void FUN_801e3c14(MM8DispatchObject *object) { DAT_801ea874[object->selector_01](); }
