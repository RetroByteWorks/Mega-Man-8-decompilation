/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_800fd100();
extern int FUN_8010488c();
void FUN_801de7d4(int param_1)

{
  *(u8 *)(param_1 + 3) = 1;
  *(u32 *)(param_1 + 0x18) = 0xffffc000;
  *(u32 *)(param_1 + 0x14) = 0;
  *(u32 *)(param_1 + 0x20) = 0x4000;
  FUN_8010488c(param_1,0x11);
  FUN_800fd100(0xa8);
  return;
}
