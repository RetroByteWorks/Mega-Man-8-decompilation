/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE06:0x801dac00.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68 | family member overlay:STAGE03:801dc174.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern int FUN_801dac54();
extern int FUN_801dae40();

void FUN_801dac00(int param_1)

{
  if (*(char *)(param_1 + 1) == '\0') {
    FUN_801dac54();
  }
  else {
    FUN_801dae40(param_1);
  }
  FUN_80104a68(param_1);
  return;
}

