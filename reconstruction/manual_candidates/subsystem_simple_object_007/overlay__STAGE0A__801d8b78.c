/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0A:0x801d8b78.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801049c0();

void FUN_801d8b78(int param_1)

{
  (*(code *)(&PTR_FUN_801e1b5c)[*(byte *)(param_1 + 2)])();
  FUN_801049c0(param_1);
  return;
}

