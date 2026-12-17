/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern u32 DAT_801b29a1;
extern int FUN_801049c0();
void FUN_801f4c50(int param_1)

{
  FUN_801049c0();
  if (DAT_801b29a1 != '\0') {
    *(u8 *)(param_1 + 1) = 8;
    *(u8 *)(param_1 + 0x54) = 0x3c;
  }
  return;
}
