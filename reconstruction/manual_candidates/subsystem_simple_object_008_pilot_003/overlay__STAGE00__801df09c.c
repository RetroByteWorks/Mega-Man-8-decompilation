/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE00:801df09c.
 * Evidence correction: table-index-scale; unattempted exact-shape single dispatch.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE00:0x801df09c.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80104a68();

void FUN_801df09c(char *param_1)

{
  PTR_FUN_801e28c8[(byte)param_1[1]]();
  if (*param_1 != '\0') {
    FUN_80104a68(param_1);
  }
  return;
}

