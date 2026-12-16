/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea8d4[];
void FUN_801e4928(MM8DispatchObject *object) { DAT_801ea8d4[object->selector_01](); }
