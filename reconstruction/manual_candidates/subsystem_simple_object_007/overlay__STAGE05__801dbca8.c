/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE05:0x801dbca8.
 * Evidence: object_management; resident target 8010559c FUN_8010559c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_8010559c();

void FUN_801dbca8(int param_1)

{
  u8 *puVar1;
  u32 uVar2;
  
  puVar1 = (u8 *)FUN_8010559c();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = 0x2f;
    puVar1[7] = 2;
    puVar1[0x25] = *(u8 *)(param_1 + 0x25);
    *(u32 *)(puVar1 + 0xc) = *(u32 *)(param_1 + 0xc);
    uVar2 = *(u32 *)(param_1 + 0x10);
    puVar1[1] = 0;
    *(u32 *)(puVar1 + 0x10) = uVar2;
  }
  return;
}

