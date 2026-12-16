/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e5c98[];
void FUN_801e4b50(MM8DispatchObject *object) { DAT_801e5c98[object->selector_07](); }
