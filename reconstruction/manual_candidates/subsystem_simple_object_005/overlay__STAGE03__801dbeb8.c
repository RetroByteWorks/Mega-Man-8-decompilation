/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e9b24[];
void FUN_801dbeb8(MM8DispatchObject *object) { DAT_801e9b24[object->selector_02](); }
