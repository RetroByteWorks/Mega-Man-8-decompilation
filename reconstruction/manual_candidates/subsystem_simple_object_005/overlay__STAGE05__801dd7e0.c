/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea464[];
void FUN_801dd7e0(MM8DispatchObject *object) { DAT_801ea464[object->selector_01](); }
