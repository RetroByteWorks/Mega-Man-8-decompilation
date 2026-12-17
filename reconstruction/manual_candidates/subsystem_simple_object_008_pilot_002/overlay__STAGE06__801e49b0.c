/* Assembly-guided iterative C matching pilot 002.
 * Identity: overlay:STAGE06:801e49b0.
 * Evidence variant: proven table-index scale correction; GCC 2.7.2 raw distance 1 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE06:0x801e49b0.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68 | resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_801047c8();
extern int FUN_80104a68();
extern int FUN_80105864();

void FUN_801e49b0(int param_1)

{
  char cVar1;
  
  PTR_FUN_801e5c90[*(byte *)(param_1 + 1)]();
  FUN_80104a68(param_1);
  cVar1 = FUN_801047c8(param_1);
  if (cVar1 == '\0') {
    FUN_80105864(param_1);
  }
  return;
}

