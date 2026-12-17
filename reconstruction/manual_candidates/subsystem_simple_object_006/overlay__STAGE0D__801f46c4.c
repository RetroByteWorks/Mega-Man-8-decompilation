/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern u32 DAT_801c73e8;
extern int FUN_8010488c();
extern int FUN_801049c0();
void FUN_801f46c4(int param_1)

{
  FUN_801049c0();
  if (DAT_801c73e8 != '\x06') {
    *(u8 *)(param_1 + 1) = 3;
    FUN_8010488c(param_1,3);
  }
  return;
}
