/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "subsystem_simple_object_006__mm8_engine_routine_types.h"
extern int FUN_80104c34();
void FUN_801db738(int param_1)

{
  char cVar1;
  
  FUN_80104c34();
  cVar1 = (*(char *)(param_1 + 0x50) + -1);
  *(char *)(param_1 + 0x50) = cVar1;
  if (cVar1 == '\0') {
    *(u8 *)(param_1 + 2) = 3;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 0x50) = 0;
  }
  return;
}
