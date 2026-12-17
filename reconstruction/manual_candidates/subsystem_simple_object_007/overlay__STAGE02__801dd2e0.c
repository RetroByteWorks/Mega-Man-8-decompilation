/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE02:0x801dd2e0.
 * Evidence: object_management; resident target 801058bc FUN_801058bc | resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104820();
extern int FUN_80104a68();
extern int FUN_801058bc();

void FUN_801dd2e0(int param_1)

{
  int iVar1;
  
  (*(code *)(&PTR_FUN_801e871c)[*(byte *)(param_1 + 1)])();
  iVar1 = FUN_80104820(param_1,0x38,0xf0);
  if (iVar1 == 0) {
    FUN_801058bc(param_1);
  }
  else {
    FUN_80104a68(param_1);
  }
  return;
}

