/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e5998[];
void FUN_801ddc80(MM8DispatchObject *object) { DAT_801e5998[object->selector_01](); }
