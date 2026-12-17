/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0A:0x801daae8.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68 | resident target 801058bc FUN_801058bc.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801047c8();
extern int FUN_80104a68();
extern int FUN_801058bc();

void FUN_801daae8(int param_1)

{
  int iVar1;
  
  (*(code *)(&PTR_FUN_801e1d6c)[*(byte *)(param_1 + 1)])();
  FUN_80104a68(param_1);
  iVar1 = FUN_801047c8(param_1);
  if (iVar1 == 0) {
    FUN_801058bc(param_1);
  }
  return;
}

