/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e9dfc[];
void FUN_801e3058(MM8DispatchObject *object) { DAT_801e9dfc[object->selector_03](); }
