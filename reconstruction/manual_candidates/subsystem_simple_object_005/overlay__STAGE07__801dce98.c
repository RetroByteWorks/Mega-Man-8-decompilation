/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e0a8c[];
void FUN_801dce98(MM8DispatchObject *object) { DAT_801e0a8c[object->selector_02](); }
