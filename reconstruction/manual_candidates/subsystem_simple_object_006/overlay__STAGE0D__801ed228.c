/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_8010488c();
void FUN_801ed228(int param_1)

{
  *(u32 *)(param_1 + 0x18) = 0xfffa0000;
  *(u32 *)(param_1 + 0x14) = 0;
  *(u32 *)(param_1 + 0x20) = 0;
  *(u8 *)(param_1 + 0x50) = 2;
  FUN_8010488c(param_1,0xb);
  return;
}
