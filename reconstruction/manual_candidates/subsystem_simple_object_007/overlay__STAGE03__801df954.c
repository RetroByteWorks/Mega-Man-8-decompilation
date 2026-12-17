/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801df954.
 * Evidence: movement; resident target 80104ccc FUN_80104ccc.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104ccc();

void FUN_801df954(int param_1)

{
  int iVar1;
  
  if (*(char *)(param_1 + 0x55) == '\x02') {
    *(u32 *)(param_1 + 0x18) = 0xffffc000;
    iVar1 = 0x20000;
  }
  else {
    if (*(int *)(param_1 + 0x18) + 0x2fffU < 0x5fff) goto LAB_801df99c;
    iVar1 = -*(int *)(param_1 + 0x20);
  }
  *(int *)(param_1 + 0x20) = iVar1;
LAB_801df99c:
  FUN_80104ccc();
  return;
}

