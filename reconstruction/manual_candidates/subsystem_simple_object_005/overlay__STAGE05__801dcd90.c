/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea44c[];
void FUN_801dcd90(MM8DispatchObject *object) { DAT_801ea44c[object->selector_02](); }
