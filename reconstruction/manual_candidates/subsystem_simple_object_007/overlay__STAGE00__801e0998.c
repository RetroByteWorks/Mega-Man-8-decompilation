/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE00:0x801e0998.
 * Evidence: object_management; resident target 801056f4 FUN_801056f4.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801056f4();

void FUN_801e0998(int param_1,u16 param_2)

{
  u16 uVar1;
  u8 *puVar2;
  
  puVar2 = (u8 *)FUN_801056f4();
  if (puVar2 != (u8 *)0x0) {
    *puVar2 = 1;
    puVar2[6] = 1;
    puVar2[7] = *(u8 *)(param_1 + 7);
    uVar1 = *(u16 *)(param_1 + 0xe);
    *(u16 *)(puVar2 + 0x12) = param_2;
    *(u16 *)(puVar2 + 0xe) = uVar1;
  }
  return;
}

