/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e713c[];
void FUN_801df1f4(MM8DispatchObject *object) { DAT_801e713c[object->selector_03](); }
