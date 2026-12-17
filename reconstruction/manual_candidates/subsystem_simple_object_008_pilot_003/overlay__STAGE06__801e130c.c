/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE06:801e130c.
 * Evidence correction: unsigned-constant-ori; pilot-002 residual with exact raw-word evidence.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided iterative C matching pilot 002.
 * Identity: overlay:STAGE06:801e130c.
 * Evidence variant: proven table-index scale correction; GCC 2.7.2 raw distance 3 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE06:0x801e130c.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80104820();
extern int FUN_80104aec();
extern int FUN_80105864();

void FUN_801e130c(int param_1)

{
  char cVar1;
  
  PTR_FUN_801e5b08[*(byte *)(param_1 + 1)]();
  FUN_80104aec(param_1,0x40u);
  cVar1 = FUN_80104820(param_1,0,0x40u);
  if (cVar1 == '\0') {
    FUN_80105864(param_1);
  }
  return;
}

