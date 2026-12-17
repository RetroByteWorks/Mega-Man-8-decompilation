/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0C:0x801e3a80.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105864();
extern u32 DAT_801b29a5;

void FUN_801e3a80(int param_1)

{
  int iVar1;
  
  iVar1 = *(int *)(param_1 + 0x5c);
  *(u32 *)(param_1 + 0xc) = *(u32 *)(iVar1 + 0xc);
  *(u32 *)(param_1 + 0x10) = *(u32 *)(iVar1 + 0x10);
  *(u8 *)(param_1 + 0x25) = *(u8 *)(iVar1 + 0x25);
  *(short *)(param_1 + 0x12) = *(short *)(param_1 + 0x12) + 0x14;
  if (DAT_801b29a5 != '\0') {
    DAT_801b29a5 = '\0';
    FUN_80105864();
  }
  return;
}

