/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e74f0[];
void FUN_801e63d0(MM8DispatchObject *object) { DAT_801e74f0[object->selector_01](); }
