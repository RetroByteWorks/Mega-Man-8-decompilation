/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e7434[];
void FUN_801e426c(MM8DispatchObject *object) { DAT_801e7434[object->selector_02](); }
