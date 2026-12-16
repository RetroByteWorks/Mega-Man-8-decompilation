/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e1204[];
void FUN_801dde40(MM8DispatchObject *object) { DAT_801e1204[object->selector_02](); }
