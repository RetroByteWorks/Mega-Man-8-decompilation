/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE08:0x801d8558.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68 | family member overlay:STAGE03:801dc174 | family member overlay:STAGE06:801dac00.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern int FUN_801d85ac();
extern int FUN_801d8798();

void FUN_801d8558(int param_1)

{
  if (*(char *)(param_1 + 1) == '\0') {
    FUN_801d85ac();
  }
  else {
    FUN_801d8798(param_1);
  }
  FUN_80104a68(param_1);
  return;
}

