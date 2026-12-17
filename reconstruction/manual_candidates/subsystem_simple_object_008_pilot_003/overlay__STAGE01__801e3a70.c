/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE01:801e3a70.
 * Evidence correction: table-index-scale; unattempted exact-shape single dispatch.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE01:0x801e3a70.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80104a68();

void FUN_801e3a70(int param_1)

{
  PTR_FUN_801e6e7c[*(byte *)(param_1 + 2)]();
  if (*(char *)(param_1 + 0x49) == '\0') {
    FUN_80104a68(param_1);
  }
  return;
}

