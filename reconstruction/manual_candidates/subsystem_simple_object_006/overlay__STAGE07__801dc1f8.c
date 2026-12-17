/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_801049c0();
extern int FUN_801dcde4();
extern int FUN_801dcdf4();
void FUN_801dc1f8(int param_1)

{
  FUN_801049c0();
  if (*(short *)(param_1 + 0x2e) < 0) {
    FUN_801dcde4(param_1);
  }
  FUN_801dcdf4(param_1);
  return;
}
