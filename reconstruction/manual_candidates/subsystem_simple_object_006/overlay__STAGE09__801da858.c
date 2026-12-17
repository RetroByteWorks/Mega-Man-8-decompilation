/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_8010488c();
extern int FUN_801049c0();
void FUN_801da858(int param_1)

{
  FUN_801049c0();
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(u8 *)(param_1 + 2) = 2;
    FUN_8010488c(param_1,2);
  }
  return;
}
