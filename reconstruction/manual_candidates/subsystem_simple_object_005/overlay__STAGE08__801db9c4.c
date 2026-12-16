/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e112c[];
void FUN_801db9c4(MM8DispatchObject *object) { DAT_801e112c[object->selector_01](); }
