/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801dc174.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern int FUN_801dc1c8();
extern int FUN_801dc3b4();

void FUN_801dc174(int param_1)

{
  if (*(char *)(param_1 + 1) == '\0') {
    FUN_801dc1c8();
  }
  else {
    FUN_801dc3b4(param_1);
  }
  FUN_80104a68(param_1);
  return;
}

