/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801dba70[];
void FUN_801d9828(MM8DispatchObject *object) { DAT_801dba70[object->selector_02](); }
