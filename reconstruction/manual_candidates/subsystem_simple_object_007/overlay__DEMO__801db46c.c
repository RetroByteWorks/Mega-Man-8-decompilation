/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:DEMO:0x801db46c.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105864();
extern u32 DAT_801b29a0;
extern u32 DAT_801b29a4;

void FUN_801db46c(int param_1)

{
  if ((*(char *)(param_1 + 0x38) != DAT_801b29a4) || (*(char *)(param_1 + 0x39) != DAT_801b29a0)) {
    FUN_80105864();
  }
  return;
}

