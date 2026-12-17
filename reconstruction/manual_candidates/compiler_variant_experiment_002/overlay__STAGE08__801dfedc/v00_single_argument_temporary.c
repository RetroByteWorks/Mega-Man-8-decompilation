/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "subsystem_simple_object_006__mm8_engine_routine_types.h"
extern int FUN_80105864();
extern int FUN_801dff4c();
void FUN_801dfedc(int param_1)

{
    int mm8_codegen_temp;
  if (*(short *)(param_1 + 0x2e) < 0) {
    FUN_801dff4c(param_1,1);
    mm8_codegen_temp = param_1;
    FUN_80105864(mm8_codegen_temp);
  }
  return;
}
