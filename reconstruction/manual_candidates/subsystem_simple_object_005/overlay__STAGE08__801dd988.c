/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e11ec[];
void FUN_801dd988(MM8DispatchObject *object) { DAT_801e11ec[object->selector_03](); }
