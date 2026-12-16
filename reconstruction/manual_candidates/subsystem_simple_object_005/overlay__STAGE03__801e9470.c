/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea124[];
void FUN_801e9470(MM8DispatchObject *object) { DAT_801ea124[object->selector_01](); }
