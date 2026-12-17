/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_801049c0();
void FUN_801dca74(int param_1)

{
  FUN_801049c0();
  if (*(char *)(param_1 + 0x52) != '\0') {
    *(u8 *)(param_1 + 0x54) = 0;
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  return;
}
