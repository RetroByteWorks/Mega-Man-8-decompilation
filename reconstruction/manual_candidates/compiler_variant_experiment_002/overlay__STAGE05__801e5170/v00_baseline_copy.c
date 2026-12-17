/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "subsystem_simple_object_006__mm8_engine_routine_types.h"
extern int FUN_801049c0();
void FUN_801e5170(int param_1)

{
  if (((int)*(short *)(param_1 + 0x2e) & 0x8000U) != 0) {
    *(u8 *)(param_1 + 1) = 3;
  }
  FUN_801049c0();
  return;
}
