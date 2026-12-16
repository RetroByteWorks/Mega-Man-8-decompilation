/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e129c[];
void FUN_801de4b8(MM8DispatchObject *object) { DAT_801e129c[object->selector_01](); }
