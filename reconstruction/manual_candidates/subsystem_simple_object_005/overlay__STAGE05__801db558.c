/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea3cc[];
void FUN_801db558(MM8DispatchObject *object) { DAT_801ea3cc[object->selector_02](); }
