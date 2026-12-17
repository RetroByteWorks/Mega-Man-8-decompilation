/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_8010488c();
extern int FUN_8010544c();
void FUN_801f32e8(int param_1)

{
  *(u32 *)(param_1 + 0x18) = 0xffff0000;
  *(u32 *)(param_1 + 0x14) = 0;
  *(u32 *)(param_1 + 0x20) = 0x4000;
  FUN_8010488c(param_1,5);
  FUN_8010544c(param_1,0x1a0);
  return;
}
