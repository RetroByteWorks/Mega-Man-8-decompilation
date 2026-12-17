/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_8010488c();
void FUN_801e72d8(int param_1)

{
  *(u8 *)(param_1 + 0x26) = 7;
  *(u8 *)(param_1 + 0x46) = 1;
  *(u8 *)(param_1 + 0x47) = 0;
  FUN_8010488c(param_1,0x24);
  *(u8 *)(param_1 + 1) = 5;
  return;
}
