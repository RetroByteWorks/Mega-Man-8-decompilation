/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern u32 DAT_801dbcce;
extern int FUN_801049c0();
void FUN_801d925c(int param_1)

{
  *(short *)(param_1 + 0x12) =
       *(short *)(&DAT_801dbcce + ((u32)*(u8 *)(param_1 + 0x3a) * 2 + 3 & 0xff) * 8) + 4;
  FUN_801049c0();
  return;
}
