/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e9dac[];
void FUN_801e20ac(MM8DispatchObject *object) { DAT_801e9dac[object->selector_03](); }
