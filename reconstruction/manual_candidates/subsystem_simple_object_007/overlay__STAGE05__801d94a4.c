/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE05:0x801d94a4.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801049c0();
extern int FUN_801d95c8();

void FUN_801d94a4(int param_1)

{
  if ((*(char *)(param_1 + 3) == '\0') && (FUN_801049c0(), *(short *)(param_1 + 0x2e) < 0)) {
    FUN_801d95c8(param_1);
  }
  return;
}

