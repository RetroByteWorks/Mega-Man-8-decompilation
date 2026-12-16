/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e7198[];
void FUN_801e0ab0(MM8DispatchObject *object) { DAT_801e7198[object->selector_02](); }
