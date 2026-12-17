/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE04:0x801e0df8.
 * Evidence: object_management; resident target 801055e4 FUN_801055e4.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801055e4();
extern int FUN_801e0df8();

u8 *
FUN_801e0df8(u32 param_1,u8 param_2,u16 param_3,u16 param_4)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)FUN_801055e4();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = 0x2a;
    puVar1[7] = param_2;
    *(u16 *)(puVar1 + 0xe) = param_3;
    *(u16 *)(puVar1 + 0x12) = param_4;
  }
  return puVar1;
}

