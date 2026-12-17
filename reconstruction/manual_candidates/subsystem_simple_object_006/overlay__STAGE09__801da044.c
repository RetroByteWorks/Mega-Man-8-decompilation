/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_801049c0();
extern int FUN_8010544c();
void FUN_801da044(int param_1)

{
  FUN_801049c0();
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(u8 *)(param_1 + 2) = 2;
    *(u8 *)(param_1 + 3) = 0;
    FUN_8010544c(param_1,0x195);
  }
  return;
}
