/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea82c[];
void FUN_801e3374(MM8DispatchObject *object) { DAT_801ea82c[object->selector_01](); }
