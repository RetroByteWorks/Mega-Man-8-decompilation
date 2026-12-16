/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801eaa68[];
void FUN_801e8454(MM8DispatchObject *object) { DAT_801eaa68[object->selector_01](); }
