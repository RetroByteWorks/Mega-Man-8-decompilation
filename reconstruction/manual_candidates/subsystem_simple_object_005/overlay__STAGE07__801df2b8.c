/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e0c50[];
void FUN_801df2b8(MM8DispatchObject *object) { DAT_801e0c50[object->selector_02](); }
