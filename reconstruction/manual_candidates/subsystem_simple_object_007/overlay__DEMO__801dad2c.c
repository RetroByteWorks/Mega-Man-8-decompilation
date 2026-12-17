/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:DEMO:0x801dad2c.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801048dc();
extern int FUN_80104b84();
extern int FUN_80105864();
extern u32 DAT_801d2850;
extern u32 DAT_801d2854;
extern u32 DAT_801d2859;

void FUN_801dad2c(int param_1)

{
  if (*(char *)(param_1 + 0x39) == DAT_801d2850) {
    FUN_801048dc(param_1,0,DAT_801d2859 + '\x14');
    if (DAT_801d2854 != '\x05') {
      FUN_80104b84(param_1);
    }
  }
  else {
    FUN_80105864();
  }
  return;
}

