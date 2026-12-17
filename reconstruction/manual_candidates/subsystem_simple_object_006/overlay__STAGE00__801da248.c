/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_8010488c();
void FUN_801da248(int param_1)

{
  if (1 < *(u8 *)(param_1 + 0x5f)) {
    *(u8 *)(param_1 + 4) = 1;
    *(u8 *)(param_1 + 0x5f) = 0;
    *(u8 *)(param_1 + 0x50) = 0x78;
    FUN_8010488c(param_1,0x39);
  }
  return;
}
