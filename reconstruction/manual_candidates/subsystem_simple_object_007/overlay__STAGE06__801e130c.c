/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE06:0x801e130c.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104820();
extern int FUN_80104aec();
extern int FUN_80105864();

void FUN_801e130c(int param_1)

{
  char cVar1;
  
  (*(code *)(&PTR_FUN_801e5b08)[*(byte *)(param_1 + 1)])();
  FUN_80104aec(param_1,0x40);
  cVar1 = FUN_80104820(param_1,0,0x40);
  if (cVar1 == '\0') {
    FUN_80105864(param_1);
  }
  return;
}

