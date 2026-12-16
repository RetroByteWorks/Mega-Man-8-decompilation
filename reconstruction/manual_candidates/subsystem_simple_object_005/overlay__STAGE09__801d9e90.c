/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801dba94[];
void FUN_801d9e90(MM8DispatchObject *object) { DAT_801dba94[object->selector_03](); }
