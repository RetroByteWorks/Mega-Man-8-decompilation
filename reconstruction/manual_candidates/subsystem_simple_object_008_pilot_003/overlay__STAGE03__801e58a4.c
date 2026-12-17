/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE03:801e58a4.
 * Evidence correction: table-index-scale; unattempted exact-shape single dispatch.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801e58a4.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80104a68();

void FUN_801e58a4(int param_1)

{
  PTR_FUN_801e9f08[*(byte *)(param_1 + 2)]();
  FUN_80104a68(param_1);
  return;
}

