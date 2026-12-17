/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801f7dbc.
 * Evidence: movement; resident target 80104c34 FUN_80104c34.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104c34();

void FUN_801f7dbc(int param_1)

{
  int iVar1;
  
  iVar1 = *(int *)(param_1 + 0x1c);
  FUN_80104c34();
  if (*(short *)(iVar1 + 0x12) <= *(short *)(param_1 + 0x12)) {
    *(u32 *)(param_1 + 0x10) = *(u32 *)(iVar1 + 0x10);
    *(u8 *)(iVar1 + 0x45) = 2;
    *(u8 *)(param_1 + 2) = 2;
  }
  return;
}

