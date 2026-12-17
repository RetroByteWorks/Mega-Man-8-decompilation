/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_801047c8();
extern int FUN_801058bc();
void FUN_801dbe9c(int param_1)

{
  int iVar1;
  
  iVar1 = FUN_801047c8();
  if (iVar1 == 0) {
    *(u8 *)(param_1 + 0x53) = 2;
    FUN_801058bc(param_1);
  }
  return;
}
