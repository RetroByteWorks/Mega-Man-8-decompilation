/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE00:801d86d8.
 * Evidence correction: table-index-scale; previously attempted GCC 2.7.2 near match.
 * GCC 2.7.2 prior raw distance: 2 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE00:0x801d86d8.
 * Evidence: object_management; resident target 801058bc FUN_801058bc.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_801047c8();
extern int FUN_80104aec();
extern int FUN_801058bc();

void FUN_801d86d8(char *param_1)

{
    int mm8_codegen_temp;
  int iVar1;
  
  PTR_FUN_801e2590[(byte)param_1[1]]();
  if (*param_1 != '\0') {
    FUN_80104aec(param_1,0x38);
    iVar1 = FUN_801047c8(param_1);
    if (iVar1 == 0) {
      mm8_codegen_temp = param_1;
      FUN_801058bc(mm8_codegen_temp);
    }
  }
  return;
}

