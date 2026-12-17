/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE0D:801df628.
 * Evidence correction: table-index-scale; unattempted exact-shape single dispatch.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801df628.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80104a68();

void FUN_801df628(char *param_1)

{
  PTR_FUN_801f840c[(byte)param_1[2]]();
  if (*param_1 != '\0') {
    FUN_80104a68(param_1);
  }
  return;
}

