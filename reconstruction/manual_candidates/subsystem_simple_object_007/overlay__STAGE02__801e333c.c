/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE02:0x801e333c.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801049c0();

void FUN_801e333c(int param_1)

{
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(u8 *)(param_1 + 1) = 2;
  }
  else {
    FUN_801049c0(param_1);
    if (*(char *)(param_1 + 0x32) != '\0') {
      *(u8 *)(param_1 + 0x32) = 0;
    }
  }
  return;
}

