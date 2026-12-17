/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE01:0x801de054.
 * Evidence: movement; resident target 80104ccc FUN_80104ccc.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104ccc();

void FUN_801de054(int param_1)

{
  if (*(char *)(param_1 + 0x55) == '\x02') {
    *(u32 *)(param_1 + 0x18) = 0xffff8000;
    *(u32 *)(param_1 + 0x20) = 0;
  }
  else if (0x5ffe < *(int *)(param_1 + 0x18) + 0x2fffU) {
    *(int *)(param_1 + 0x20) = -*(int *)(param_1 + 0x20);
  }
  FUN_80104ccc();
  return;
}

