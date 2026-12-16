/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea75c[];
void FUN_801e1e64(MM8DispatchObject *object) { DAT_801ea75c[object->selector_03](); }
