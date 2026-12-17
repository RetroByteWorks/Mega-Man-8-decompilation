/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "subsystem_simple_object_006__mm8_engine_routine_types.h"
extern u32 DAT_801b296e;
extern int FUN_80105864();
void FUN_801d9590(int param_1)

{
  if ((*(char *)(param_1 + 0x3c) != '\0') && (*(char *)(param_1 + 0x3b) != DAT_801b296e)) {
    FUN_80105864();
  }
  return;
}
