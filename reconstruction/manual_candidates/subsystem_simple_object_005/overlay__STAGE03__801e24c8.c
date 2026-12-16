/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e9dc0[];
void FUN_801e24c8(MM8DispatchObject *object) { DAT_801e9dc0[object->selector_03](); }
