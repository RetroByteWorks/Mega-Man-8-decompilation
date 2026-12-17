/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_80104ccc();
void FUN_801db5e0(int param_1)

{
  if (*(char *)(param_1 + 3) == '\0') {
    *(u32 *)(param_1 + 0x18) = 0xfffff000;
    *(u32 *)(param_1 + 0x20) = 0xfffff000;
    *(u8 *)(param_1 + 0x53) = 0;
    *(char *)(param_1 + 3) = *(char *)(param_1 + 3) + '\x01';
  }
  FUN_80104ccc();
  return;
}
