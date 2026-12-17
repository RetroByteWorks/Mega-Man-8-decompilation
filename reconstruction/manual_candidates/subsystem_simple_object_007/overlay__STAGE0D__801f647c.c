/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801f647c.
 * Evidence: movement; resident target 80104c34 FUN_80104c34.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104c34();

void FUN_801f647c(int param_1)

{
  FUN_80104c34();
  *(char *)(param_1 + 0x54) = *(char *)(param_1 + 0x54) + -1;
  if (*(char *)(param_1 + 0x54) == '\0') {
    *(u8 *)(param_1 + 0x54) = 0x14;
    *(char *)(param_1 + 1) = *(char *)(param_1 + 1) + '\x01';
  }
  return;
}

