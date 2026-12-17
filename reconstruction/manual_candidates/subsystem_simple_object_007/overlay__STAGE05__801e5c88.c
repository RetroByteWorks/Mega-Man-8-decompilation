/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE05:0x801e5c88.
 * Evidence: object_management; resident target 801058bc FUN_801058bc.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801058bc();
extern int FUN_801e62f0();

void FUN_801e5c88(char *param_1)

{
  char cVar1;
  
  param_1[5] = '\0';
  (*(code *)(&PTR_LAB_801ea96c)[(byte)param_1[1]])();
  if ((*param_1 != '\0') && (cVar1 = FUN_801e62f0(param_1), cVar1 != '\0')) {
    FUN_801058bc(param_1);
  }
  return;
}

