/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea398[];
void FUN_801daa9c(MM8DispatchObject *object) { DAT_801ea398[object->selector_02](); }
