/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea778[];
void FUN_801e253c(MM8DispatchObject *object) { DAT_801ea778[object->selector_02](); }
