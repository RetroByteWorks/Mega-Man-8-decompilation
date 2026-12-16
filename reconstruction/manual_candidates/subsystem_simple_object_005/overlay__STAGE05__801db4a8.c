/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea3c0[];
void FUN_801db4a8(MM8DispatchObject *object) { DAT_801ea3c0[object->selector_02](); }
