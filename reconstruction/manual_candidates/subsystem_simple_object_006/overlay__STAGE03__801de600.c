/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_8010488c();
void FUN_801de600(int param_1)

{
  if ((*(short *)(param_1 + 0x2e) < 0) && (*(char *)(param_1 + 0x30) == '\x01')) {
    *(u8 *)(param_1 + 0x25) = *(u8 *)(param_1 + 0x25) ^ 0x40;
    FUN_8010488c(param_1,0);
  }
  return;
}
