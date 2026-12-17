/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0B:0x801e68d8.
 * Evidence: object_management; resident target 80105864 FUN_80105864 | resident target 80104a68 FUN_80104a68 | family member overlay:STAGE03:801e6e48.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern int FUN_80105864();
extern int FUN_801e69b4();

void FUN_801e68d8(int param_1)

{
    int mm8_codegen_temp;
  if ((**(char **)(param_1 + 0x44) == '\0') ||
     ((*(uint *)(*(char **)(param_1 + 0x44) + 4) & 0xffff0000) != 0xe0000)) {
    mm8_codegen_temp = param_1;
    FUN_80105864(mm8_codegen_temp);
  }
  else {
    FUN_801e69b4(param_1);
    FUN_80104a68(param_1);
  }
  return;
}

