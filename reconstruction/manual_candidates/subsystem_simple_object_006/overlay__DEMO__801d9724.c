/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_80105770();
void FUN_801d9724(u8 param_1)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)FUN_80105770();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = 0x25;
    puVar1[7] = 3;
    puVar1[0x39] = param_1;
  }
  return;
}
