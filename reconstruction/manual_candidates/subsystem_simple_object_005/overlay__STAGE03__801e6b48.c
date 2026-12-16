/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801e9f44[];
void FUN_801e6b48(MM8DispatchObject *object) { DAT_801e9f44[object->selector_01](); }
