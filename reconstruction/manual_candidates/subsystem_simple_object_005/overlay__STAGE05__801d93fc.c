/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea2e0[];
void FUN_801d93fc(MM8DispatchObject *object) { DAT_801ea2e0[object->selector_02](); }
