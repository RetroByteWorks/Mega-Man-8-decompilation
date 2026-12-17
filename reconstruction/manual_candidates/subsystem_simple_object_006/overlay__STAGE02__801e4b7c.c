/* Assembly-guided manual reconstruction; field-level C translation of the target routine. */
#include "mm8_engine_routine_types.h"
extern int FUN_801056f4();
void FUN_801e4b7c(void)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)FUN_801056f4();
  if (puVar1 != (u8 *)0x0) {
    puVar1[6] = 0x2c;
    *(u16 *)(puVar1 + 0xe) = 0x1f8;
    *puVar1 = 1;
    puVar1[7] = 1;
    *(u16 *)(puVar1 + 0x12) = 0x558;
  }
  return;
}
