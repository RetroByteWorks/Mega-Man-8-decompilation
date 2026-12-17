/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0A:0x801e1670.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801048dc();
extern int FUN_80104a68();
extern u32 DAT_801d292c;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e1670(int param_1)

{
  uint uVar1;
  
  *(u16 *)(param_1 + 0xe) = *(u16 *)(*(int *)(param_1 + 0x14) + 0xe);
  uVar1 = (uint)*(ushort *)(*(int *)(param_1 + 0x14) + 0x12) - (uint)DAT_801d292c;
  if ((0 < (int)(uVar1 * 0x10000)) && ((uVar1 & 0xffff) >> 4 < 0xc)) {
    FUN_801048dc(param_1,8);
    FUN_80104a68(param_1);
  }
  return;
}

