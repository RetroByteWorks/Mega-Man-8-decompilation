/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0A:0x801dfc70.
 * Evidence: object_management; resident target 80105864 FUN_80105864 | resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801047c8();
extern int FUN_80104a68();
extern int FUN_80105864();

void FUN_801dfc70(char *param_1)

{
  int iVar1;
  
  (*(code *)(&PTR_FUN_801e1f98)[(byte)param_1[1]])();
  if (*param_1 != '\0') {
    iVar1 = FUN_801047c8(param_1);
    if (iVar1 == 0) {
      FUN_80105864(param_1);
    }
    FUN_80104a68(param_1);
  }
  return;
}

