/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_8010488c();
void FUN_801d8c98(int param_1)

{
  if (*(short *)(param_1 + 0x2e) < 0) {
    FUN_8010488c(param_1,0xb);
    *(u8 *)(param_1 + 3) = 1;
    *(u8 *)(param_1 + 0x54) = 0x5a;
  }
  return;
}
