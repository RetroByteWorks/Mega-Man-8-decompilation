/* Assembly-guided manual reconstruction; selector/table dispatcher. */
#include "mm8_dispatch_family_types.h"
extern MM8Callback DAT_801ea404[];
void FUN_801dc188(MM8DispatchObject *object) { DAT_801ea404[object->selector_02](); }
