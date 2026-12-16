/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e6ecc[];
void FUN_801dd9d4(MM8DispatchObject *object) { DAT_801e6ecc[object->selector_02](); }
