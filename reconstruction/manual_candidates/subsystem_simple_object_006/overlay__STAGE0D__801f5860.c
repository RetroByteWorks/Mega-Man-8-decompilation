/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_801049c0();
void FUN_801f5860(int param_1)

{
  FUN_801049c0();
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(u8 *)(param_1 + 1) = 2;
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 0x54) = 0x3c;
  }
  return;
}
