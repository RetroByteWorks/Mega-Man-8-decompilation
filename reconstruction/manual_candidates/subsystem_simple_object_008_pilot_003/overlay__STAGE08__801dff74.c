/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE08:801dff74.
 * Evidence correction: table-index-scale; unattempted exact-shape single dispatch.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE08:0x801dff74.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern int FUN_801dfa68();

void FUN_801dff74(char *param_1)

{
  PTR_FUN_801e1334[(byte)param_1[2]]();
  if (*param_1 != '\0') {
    FUN_801dfa68(param_1,param_1[0x52]);
    FUN_80104a68(param_1);
  }
  return;
}

