/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_8010488c();
extern int FUN_801d9b58();
void FUN_801d93c0(int param_1)

{
  *(u8 *)(param_1 + 1) = 3;
  FUN_801d9b58();
  FUN_8010488c(param_1,1);
  return;
}
