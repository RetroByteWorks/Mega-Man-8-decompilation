/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE01:0x801e589c.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105864();
extern int FUN_801e5908();
extern int FUN_801e5950();

void FUN_801e589c(int param_1)

{
  if (*(char *)(param_1 + 1) == '\0') {
    if (*(char *)(param_1 + 7) == '\0') {
      FUN_801e5908();
    }
    else {
      if (*(char *)(param_1 + 7) != '\x01') {
        return;
      }
      FUN_801e5950(param_1);
    }
    FUN_80105864(param_1);
  }
  return;
}

