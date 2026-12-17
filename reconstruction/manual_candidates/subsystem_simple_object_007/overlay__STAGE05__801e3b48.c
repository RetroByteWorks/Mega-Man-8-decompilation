/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE05:0x801e3b48.
 * Evidence: object_management; resident target 8010559c FUN_8010559c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104d68();
extern int FUN_8010559c();

void FUN_801e3b48(void)

{
  ushort uVar1;
  u8 *puVar2;
  
  puVar2 = (u8 *)FUN_8010559c();
  if (puVar2 != (u8 *)0x0) {
    *puVar2 = 1;
    puVar2[6] = 0x4a;
    puVar2[7] = 0;
    *(u16 *)(puVar2 + 0xe) = 0x4d0;
    uVar1 = FUN_80104d68();
    *(ushort *)(puVar2 + 0x12) = (uVar1 & 0xf) + 0x360;
  }
  return;
}

