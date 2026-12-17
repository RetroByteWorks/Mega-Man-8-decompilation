/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE00:0x801e0b08.
 * Evidence: object_management; resident target 8010559c FUN_8010559c | resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_8010559c();
extern int FUN_80105864();

void FUN_801e0b08(u32 param_1)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)FUN_8010559c();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = 6;
    *(u32 *)(puVar1 + 0xc) = 0x14f00000;
    puVar1[7] = 0;
    *(u32 *)(puVar1 + 0x10) = 0x1980000;
    FUN_80105864(param_1);
  }
  return;
}

