/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_8010488c();
void FUN_801dbb90(int param_1)

{
  FUN_8010488c(param_1,0xb);
  *(u8 *)(param_1 + 1) = 1;
  *(u8 *)(param_1 + 2) = 0;
  return;
}
