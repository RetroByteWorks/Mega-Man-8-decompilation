/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e0c08[];
void FUN_801df1a4(MM8DispatchObject *object) { DAT_801e0c08[object->selector_01](); }
