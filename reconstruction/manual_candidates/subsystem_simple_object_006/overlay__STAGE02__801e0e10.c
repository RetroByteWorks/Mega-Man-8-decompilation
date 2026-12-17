/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_80104c34();
extern int FUN_80104ccc();
void FUN_801e0e10(int param_1)

{
  if (*(int *)(param_1 + 0x18) < -0x5bfff) {
    *(u32 *)(param_1 + 0x18) = 0xfffa0000;
    FUN_80104c34();
  }
  else {
    FUN_80104ccc();
  }
  return;
}
