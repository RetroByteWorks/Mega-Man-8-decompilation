/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE00:0x801e06e8.
 * Evidence: movement; resident target 80104ccc FUN_80104ccc.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104ccc();

void FUN_801e06e8(int param_1)

{
  u32 uVar1;
  
  uVar1 = 0xffffc000;
  if (0x8000 < *(int *)(param_1 + 0x18) + 0x4000U) {
    *(int *)(param_1 + 0x20) = -*(int *)(param_1 + 0x20);
    if (0 < *(int *)(param_1 + 0x18)) {
      uVar1 = 0x4000;
    }
    *(u32 *)(param_1 + 0x18) = uVar1;
  }
  FUN_80104ccc();
  return;
}

