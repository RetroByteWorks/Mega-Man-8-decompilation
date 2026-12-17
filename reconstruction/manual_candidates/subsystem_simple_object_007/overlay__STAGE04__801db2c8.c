/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE04:0x801db2c8.
 * Evidence: object_management; resident target 801056f4 FUN_801056f4 | resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801056f4();
extern int FUN_80105864();

void FUN_801db2c8(int param_1)

{
  u8 *puVar1;
  int iVar2;
  
  puVar1 = (u8 *)FUN_801056f4();
  if (puVar1 != (u8 *)0x0) {
    *puVar1 = 1;
    puVar1[6] = 0xd;
    *(u32 *)(puVar1 + 0xc) = *(u32 *)(param_1 + 0xc);
    iVar2 = *(int *)(param_1 + 0x10);
    puVar1[1] = 0;
    *(int *)(puVar1 + 0x10) = iVar2 + 0x180000;
  }
  FUN_80105864(param_1);
  return;
}

