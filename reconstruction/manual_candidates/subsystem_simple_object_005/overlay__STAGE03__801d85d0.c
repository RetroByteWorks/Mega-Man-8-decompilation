/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e9910[];
void FUN_801d85d0(MM8DispatchObject *object) { DAT_801e9910[object->selector_01](); }
