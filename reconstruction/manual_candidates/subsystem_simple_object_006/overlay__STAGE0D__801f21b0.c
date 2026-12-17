/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_801049c0();
extern int FUN_801f2d9c();
extern int FUN_801f2dac();
void FUN_801f21b0(int param_1)

{
  FUN_801049c0();
  if (*(short *)(param_1 + 0x2e) < 0) {
    FUN_801f2d9c(param_1);
  }
  FUN_801f2dac(param_1);
  return;
}
