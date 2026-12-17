/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE00:0x801dae9c.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801049c0();

void FUN_801dae9c(int param_1)

{
  (*(code *)(&PTR_FUN_801e2740)[*(byte *)(param_1 + 3)])();
  FUN_801049c0(param_1);
  return;
}

