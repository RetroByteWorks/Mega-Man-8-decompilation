/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "subsystem_simple_object_006__mm8_engine_routine_types.h"
extern u32 DAT_801ea488;
extern int FUN_8010488c();
void FUN_801df218(int param_1)

{
  FUN_8010488c(param_1,6);
  *(undefined **)(param_1 + 0x3c) = &DAT_801ea488;
  *(u8 *)(param_1 + 0x25) = 0;
  *(u16 *)(param_1 + 0x4a) = 0;
  *(u8 *)(param_1 + 3) = 0;
  *(char *)(param_1 + 2) = (*(char *)(param_1 + 2) + '\x01');
  return;
}
