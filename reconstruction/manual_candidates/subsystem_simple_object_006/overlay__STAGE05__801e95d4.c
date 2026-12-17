/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_801058bc();
extern u32 _DAT_8015e24a;
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e95d4(int param_1)

{
  *(u8 *)(param_1 + 1) = 1;
  *(u8 *)(param_1 + 2) = 0;
  if (*(short *)(param_1 + 0xe) < _DAT_8015e24a) {
    FUN_801058bc();
  }
  return;
}
