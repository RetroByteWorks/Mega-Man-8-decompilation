/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e7250[];
void FUN_801e11e8(MM8DispatchObject *object) { DAT_801e7250[object->selector_02](); }
