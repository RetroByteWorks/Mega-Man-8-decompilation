/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e1c74[];
void FUN_801d9cac(MM8DispatchObject *object) { DAT_801e1c74[object->selector_03](); }
