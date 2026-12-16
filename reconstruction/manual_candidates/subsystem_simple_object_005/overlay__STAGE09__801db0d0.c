/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801dbb10[];
void FUN_801db0d0(MM8DispatchObject *object) { DAT_801dbb10[object->selector_01](); }
