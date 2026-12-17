/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE0D:0x801dd558.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_801049c0();
extern int FUN_801df14c();

void FUN_801dd558(int param_1)

{
  (*(code *)(&PTR_FUN_801f8364)[*(byte *)(param_1 + 3)])();
  FUN_801049c0(param_1);
  FUN_801df14c(param_1);
  return;
}

