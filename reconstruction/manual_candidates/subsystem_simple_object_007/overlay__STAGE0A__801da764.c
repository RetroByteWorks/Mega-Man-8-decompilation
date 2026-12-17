/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0A:0x801da764.
 * Evidence: movement; resident target 80104ccc FUN_80104ccc | family member overlay:STAGE01:801db228.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104ccc();

void FUN_801da764(int param_1,int param_2)

{
  if ((*(uint *)(param_1 + 0x1c) & 0x80000000) == (param_2 - *(int *)(param_1 + 0x14) & 0x80000000U)
     ) {
    *(uint *)(param_1 + 0x14) = *(int *)(param_1 + 0x14) + *(uint *)(param_1 + 0x1c);
  }
  else {
    *(int *)(param_1 + 0x14) = param_2;
  }
  FUN_80104ccc(param_1);
  return;
}

