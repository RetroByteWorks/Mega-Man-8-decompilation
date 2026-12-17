/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_8010488c();
void FUN_801e077c(int param_1)

{
  if (*(char *)(*(int *)(param_1 + 0x58) + 0x51) == '\x01') {
    FUN_8010488c(param_1,10);
    *(u8 *)(param_1 + 2) = 1;
  }
  return;
}
