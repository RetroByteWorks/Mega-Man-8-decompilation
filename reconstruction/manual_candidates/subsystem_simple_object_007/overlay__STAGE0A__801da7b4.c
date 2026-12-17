/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0A:0x801da7b4.
 * Evidence: object_management; resident target 8010559c FUN_8010559c | family member overlay:STAGE01:801db278.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_8010559c();

void FUN_801da7b4(int param_1)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)FUN_8010559c();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = 10;
    puVar1[7] = 2;
    *(u32 *)(puVar1 + 0xc) = *(u32 *)(param_1 + 0xc);
    *(int *)(puVar1 + 0x10) = *(int *)(param_1 + 0x10) + -0x80000;
    *(u32 *)(puVar1 + 0x14) = *(u32 *)(param_1 + 0x14);
    puVar1[0x25] = *(byte *)(param_1 + 0x25) ^ 0x40;
  }
  return;
}

