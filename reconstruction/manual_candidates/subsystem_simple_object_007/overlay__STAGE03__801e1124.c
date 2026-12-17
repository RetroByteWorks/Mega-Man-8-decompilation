/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801e1124.
 * Evidence: movement; resident target 80104d18 FUN_80104d18.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104d18();

void FUN_801e1124(int param_1)

{
  if (*(int *)(param_1 + 0x1c) == 0) {
    *(u8 *)(*(int *)(param_1 + 0x4c) + 0x50) = 4;
    *(u32 *)(param_1 + 0x1c) = 0x40;
    *(u8 *)(param_1 + 0x46) = 1;
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
  }
  else {
    *(int *)(param_1 + 0x1c) = *(int *)(param_1 + 0x1c) + -1;
    FUN_80104d18();
  }
  return;
}

