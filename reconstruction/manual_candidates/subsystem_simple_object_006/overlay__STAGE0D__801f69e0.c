/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern u32 DAT_801b29a2;
extern int FUN_80104c34();
void FUN_801f69e0(int param_1)

{
  FUN_80104c34();
  if (*(short *)(param_1 + 0xe) < 0x960) {
    *(u8 *)(param_1 + 1) = 2;
    DAT_801b29a2 = 1;
  }
  return;
}
