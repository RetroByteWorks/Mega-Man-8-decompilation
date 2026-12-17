/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE05:801e5c88.
 * Evidence correction: table-index-scale; previously attempted GCC 2.7.2 near match.
 * GCC 2.7.2 prior raw distance: 2 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE05:0x801e5c88.
 * Evidence: object_management; resident target 801058bc FUN_801058bc.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_801058bc();
extern int FUN_801e62f0();

void FUN_801e5c88(char *param_1)

{
    int mm8_codegen_temp;
  char cVar1;
  
  param_1[5] = '\0';
  PTR_LAB_801ea96c[(byte)param_1[1]]();
  if ((*param_1 != '\0') && (cVar1 = FUN_801e62f0(param_1), cVar1 != '\0')) {
    mm8_codegen_temp = param_1;
    FUN_801058bc(mm8_codegen_temp);
  }
  return;
}

