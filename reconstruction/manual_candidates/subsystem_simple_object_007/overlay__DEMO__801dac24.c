/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:DEMO:0x801dac24.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104b84();
extern int FUN_80105864();
extern u32 DAT_801d2850;
extern u32 DAT_801d2854;

void FUN_801dac24(int param_1)

{
  if (*(char *)(param_1 + 0x39) == DAT_801d2850) {
    if (DAT_801d2854 != '\x05') {
      FUN_80104b84();
    }
  }
  else {
    FUN_80105864();
  }
  return;
}

