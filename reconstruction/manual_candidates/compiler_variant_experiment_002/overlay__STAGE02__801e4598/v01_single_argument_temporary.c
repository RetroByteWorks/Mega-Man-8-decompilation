/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE02:0x801e4598.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern int FUN_801e45fc();
extern int FUN_801e4764();

void FUN_801e4598(char *param_1)

{
    int mm8_codegen_temp;
  if (param_1[2] == '\0') {
    FUN_801e45fc();
  }
  else {
    mm8_codegen_temp = param_1;
    FUN_801e4764(mm8_codegen_temp);
  }
  if (*param_1 != '\0') {
    FUN_80104a68(param_1);
  }
  return;
}

