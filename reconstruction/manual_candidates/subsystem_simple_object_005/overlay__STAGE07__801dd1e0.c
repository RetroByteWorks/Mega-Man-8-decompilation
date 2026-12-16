/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e0aec[];
void FUN_801dd1e0(MM8DispatchObject *object) { DAT_801e0aec[object->selector_01](); }
