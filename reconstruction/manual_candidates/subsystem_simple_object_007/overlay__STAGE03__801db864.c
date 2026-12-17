/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801db864.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801047c8();
extern int FUN_80104aec();
extern int FUN_80105864();

void FUN_801db864(int param_1)

{
  int iVar1;
  
  (*(code *)(&PTR_FUN_801e9b04)[*(byte *)(param_1 + 1)])();
  FUN_80104aec(param_1,0x40);
  iVar1 = FUN_801047c8(param_1);
  if (iVar1 == 0) {
    FUN_80105864(param_1);
  }
  return;
}

