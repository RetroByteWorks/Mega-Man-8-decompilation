/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea118[];
void FUN_801e91bc(MM8DispatchObject *object) { DAT_801ea118[object->selector_01](); }
