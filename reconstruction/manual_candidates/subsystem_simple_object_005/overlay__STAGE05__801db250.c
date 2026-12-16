/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea3ac[];
void FUN_801db250(MM8DispatchObject *object) { DAT_801ea3ac[object->selector_02](); }
