/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e113c[];
void FUN_801dbb38(MM8DispatchObject *object) { DAT_801e113c[object->selector_02](); }
