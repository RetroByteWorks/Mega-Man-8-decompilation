/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE00:0x801d8e14.
 * Evidence: object_management; resident target 8010559c FUN_8010559c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_8010544c();
extern int FUN_8010559c();

void FUN_801d8e14(int param_1)

{
  u8 *puVar1;
  int iVar2;
  
  puVar1 = (u8 *)FUN_8010559c();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = 4;
    puVar1[7] = 3;
    iVar2 = 0x140000;
    if (*(char *)(param_1 + 0x25) == '\0') {
      iVar2 = -0x140000;
    }
    *(int *)(puVar1 + 0xc) = *(int *)(param_1 + 0xc) + iVar2;
    *(u32 *)(puVar1 + 0x10) = *(u32 *)(param_1 + 0x10);
    puVar1[0x25] = *(u8 *)(param_1 + 0x25);
    FUN_8010544c(param_1,0xc);
  }
  return;
}

