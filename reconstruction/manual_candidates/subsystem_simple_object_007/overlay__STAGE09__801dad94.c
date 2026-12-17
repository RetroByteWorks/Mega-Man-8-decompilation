/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE09:0x801dad94.
 * Evidence: object_management; resident target 8010559c FUN_8010559c | resident target 8010559c FUN_8010559c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_8010559c();

void FUN_801dad94(u32 param_1)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)FUN_8010559c();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = 0x55;
    puVar1[7] = 0;
    *(u32 *)(puVar1 + 0x50) = param_1;
  }
  puVar1 = (u8 *)FUN_8010559c();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = 0x55;
    puVar1[7] = 2;
    *(u32 *)(puVar1 + 0x50) = param_1;
  }
  return;
}

