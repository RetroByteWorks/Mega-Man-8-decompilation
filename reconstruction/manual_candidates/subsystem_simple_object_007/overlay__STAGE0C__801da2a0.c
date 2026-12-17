/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0C:0x801da2a0.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68 | family member overlay:STAGE03:801dc174 | family member overlay:STAGE06:801dac00 | family member overlay:STAGE08:801d8558.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern int FUN_801da2f4();
extern int FUN_801da4e0();

void FUN_801da2a0(int param_1)

{
  if (*(char *)(param_1 + 1) == '\0') {
    FUN_801da2f4();
  }
  else {
    FUN_801da4e0(param_1);
  }
  FUN_80104a68(param_1);
  return;
}

