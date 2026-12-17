/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE03:801db864.
 * Evidence correction: unsigned-constant-ori; pilot-002 residual with exact raw-word evidence.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided iterative C matching pilot 002.
 * Identity: overlay:STAGE03:801db864.
 * Evidence variant: proven table-index scale correction; GCC 2.7.2 raw distance 2 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801db864.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_801047c8();
extern int FUN_80104aec();
extern int FUN_80105864();

void FUN_801db864(int param_1)

{
  int iVar1;
  
  PTR_FUN_801e9b04[*(byte *)(param_1 + 1)]();
  FUN_80104aec(param_1,0x40u);
  iVar1 = FUN_801047c8(param_1);
  if (iVar1 == 0) {
    FUN_80105864(param_1);
  }
  return;
}

