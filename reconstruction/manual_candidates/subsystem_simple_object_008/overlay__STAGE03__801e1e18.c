/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE03:0x801e1e18.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_801049c0();
extern int FUN_801e3a0c();

void FUN_801e1e18(int param_1)

{
  (*(code *)(&PTR_FUN_801e9da0)[*(byte *)(param_1 + 3)])();
  FUN_801049c0(param_1);
  FUN_801e3a0c(param_1);
  return;
}

