/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e11ac[];
void FUN_801dcdc0(MM8DispatchObject *object) { DAT_801e11ac[object->selector_03](); }
