/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801dc09c.
 * Evidence: object_management; resident target 8010559c FUN_8010559c.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_8010559c();

void FUN_801dc09c(int param_1,int param_2,int param_3)

{
  u8 *puVar1;
  
  puVar1 = (u8 *)FUN_8010559c();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = (*(u8 *)(param_1 + 0x54));
    puVar1[7] = *(u8 *)(param_1 + 0x55);
    *(int *)(puVar1 + 0xc) = param_2 + *(int *)(param_1 + 0xc);
    *(int *)(puVar1 + 0x10) = param_3 + *(int *)(param_1 + 0x10);
  }
  return;
}

