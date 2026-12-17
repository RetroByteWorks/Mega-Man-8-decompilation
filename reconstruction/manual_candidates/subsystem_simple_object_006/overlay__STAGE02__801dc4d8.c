/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_801049c0();
void FUN_801dc4d8(int param_1)

{
  if (((int)*(short *)(param_1 + 0x2e) & 0x8000U) == 0) {
    FUN_801049c0();
  }
  else {
    *(u8 *)(param_1 + 2) = 2;
  }
  return;
}
