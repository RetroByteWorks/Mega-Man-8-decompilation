/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE00:0x801d86d8.
 * Evidence: object_management; resident target 801058bc FUN_801058bc.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801047c8();
extern int FUN_80104aec();
extern int FUN_801058bc();

void FUN_801d86d8(char *param_1)

{
  int iVar1;
  
  (*(code *)(&PTR_FUN_801e2590)[(byte)param_1[1]])();
  if (*param_1 != '\0') {
    FUN_80104aec(param_1,0x38);
    iVar1 = FUN_801047c8(param_1);
    if (iVar1 == 0) {
      FUN_801058bc(param_1);
    }
  }
  return;
}

