/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "subsystem_simple_object_006__mm8_engine_routine_types.h"
extern int FUN_8010488c();
void FUN_801de914(int param_1)

{
  u32 uVar1;
  
  uVar1 = 0xfff80000;
  if ((*(u8 *)(param_1 + 0x25) & 0x40) != 0) {
    uVar1 = 0x80000;
  }
  *(u32 *)(param_1 + 0x14) = uVar1;
  *(u32 *)(param_1 + 0x18) = 0xffff4000;
  FUN_8010488c(param_1,0x1a);
  return;
}
