/* Assembly-guided iterative C matching pilot 004.
 * Identity: overlay:STAGE05:801e5c88.
 * Evidence correction: signed-byte-return-signature; derived from pilot-003 raw words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE05:801e5c88.
 * Evidence correction: table-index-scale; previously attempted GCC 2.7.2 near match.
 * GCC 2.7.2 prior raw distance: 2 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE05:0x801e5c88.
 * Evidence: object_management; resident target 801058bc FUN_801058bc.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_801058bc();
extern char FUN_801e62f0();

void FUN_801e5c88(char *param_1)

{
  char cVar1;
  
  param_1[5] = '\0';
  PTR_LAB_801ea96c[(byte)param_1[1]]();
  if ((*param_1 != '\0') && (cVar1 = FUN_801e62f0(param_1), cVar1 != '\0')) {
    FUN_801058bc(param_1);
  }
  return;
}

