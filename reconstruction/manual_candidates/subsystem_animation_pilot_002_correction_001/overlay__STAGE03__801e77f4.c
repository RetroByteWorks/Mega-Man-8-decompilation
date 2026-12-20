/* Assembly-guided manual reconstruction; animation pilot 002 contract correction.
 * Identity: overlay:STAGE03:0x801e77f4.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68 | resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern void FUN_801049c0(int);
extern int FUN_80104a68();
extern int FUN_80105864();
extern int FUN_801e78e8();

void FUN_801e77f4(int param_1)

{
  FUN_801e78e8();
  FUN_801049c0(param_1);
  if (**(char **)(param_1 + 0x44) == '\0') {
    FUN_80105864(param_1);
  }
  else {
    FUN_80104a68(param_1);
  }
  return;
}


