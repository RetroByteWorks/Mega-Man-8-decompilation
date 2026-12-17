/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "subsystem_simple_object_006__mm8_engine_routine_types.h"
extern int FUN_80105864();
extern int FUN_801058bc();
void FUN_801d904c(int param_1)

{
  if (*(u8 *)(param_1 + 7) < 2) {
    FUN_801058bc();
  }
  else {
    FUN_80105864();
  }
  return;
}
