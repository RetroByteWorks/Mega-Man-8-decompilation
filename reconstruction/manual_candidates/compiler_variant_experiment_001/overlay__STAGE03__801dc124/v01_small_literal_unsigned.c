/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "subsystem_simple_object_006__mm8_engine_routine_types.h"
extern int FUN_80105770();
void FUN_801dc124(u16 param_1,u16 param_2)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)FUN_80105770();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1U;
    puVar1[6] = 0;
    *(u16 *)(puVar1 + 0xe) = param_1;
    *(u16 *)(puVar1 + 0x12) = param_2;
  }
  return;
}
