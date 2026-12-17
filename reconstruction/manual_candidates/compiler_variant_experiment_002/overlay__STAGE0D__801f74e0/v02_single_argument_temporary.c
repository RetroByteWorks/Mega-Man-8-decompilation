/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801f74e0.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68 | family member overlay:STAGE02:801e4598.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern int FUN_801f7544();
extern int FUN_801f76ac();

void FUN_801f74e0(char *param_1)

{
    int mm8_codegen_temp;
  if (param_1[2] == '\0') {
    FUN_801f7544();
  }
  else {
    mm8_codegen_temp = param_1;
    FUN_801f76ac(mm8_codegen_temp);
  }
  if (*param_1 != '\0') {
    FUN_80104a68(param_1);
  }
  return;
}

