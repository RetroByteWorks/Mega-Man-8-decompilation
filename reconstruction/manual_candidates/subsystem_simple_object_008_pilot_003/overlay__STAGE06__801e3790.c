/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE06:801e3790.
 * Evidence correction: table-index-scale; unattempted exact-shape single dispatch.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE06:0x801e3790.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80104a68();

void FUN_801e3790(int param_1)

{
  PTR_FUN_801e5c14[*(byte *)(param_1 + 0x44)]();
  FUN_80104a68(param_1);
  return;
}

