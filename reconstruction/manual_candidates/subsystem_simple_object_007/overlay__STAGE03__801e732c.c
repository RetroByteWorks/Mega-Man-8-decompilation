/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801e732c.
 * Evidence: object_management; resident target 80105864 FUN_80105864 | resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801049c0();
extern int FUN_80104a68();
extern int FUN_80105864();
extern int FUN_801e7520();

void FUN_801e732c(u32 param_1)

{
  int iVar1;
  
  iVar1 = FUN_801e7520();
  if (iVar1 == 0) {
    FUN_80105864(param_1);
  }
  else {
    FUN_801049c0(param_1);
    FUN_80104a68(param_1);
  }
  return;
}

