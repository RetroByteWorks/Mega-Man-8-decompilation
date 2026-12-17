/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0C:0x801e8a78.
 * Evidence: object_management; resident target 801056f4 FUN_801056f4.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801056f4();

void FUN_801e8a78(u32 param_1)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)FUN_801056f4();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = 0x33;
    puVar1[7] = 2;
    *(u16 *)(puVar1 + 0xe) = 0x1070;
    *(u16 *)(puVar1 + 0x12) = 0xba0;
    *(u32 *)(puVar1 + 0x1c) = param_1;
    puVar1[1] = 0;
    puVar1[2] = 0;
    puVar1[3] = 0;
    puVar1[4] = 0;
  }
  return;
}

