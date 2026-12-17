/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE01:0x801d963c.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801049c0();

void FUN_801d963c(int param_1)

{
  (*(code *)(&PTR_FUN_801e6720)[*(byte *)(param_1 + 2)])();
  FUN_801049c0(param_1);
  return;
}

