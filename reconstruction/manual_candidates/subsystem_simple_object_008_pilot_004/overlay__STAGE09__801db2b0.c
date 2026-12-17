/* Assembly-guided iterative C matching pilot 004.
 * Identity: overlay:STAGE09:801db2b0.
 * Evidence correction: byte-global-and-local-state-widths; derived from pilot-003 raw words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE09:801db2b0.
 * Evidence correction: table-index-scale; previously attempted GCC 2.7.2 near match.
 * GCC 2.7.2 prior raw distance: 5 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE09:0x801db2b0.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern byte DAT_8015a005;

void FUN_801db2b0(char *param_1)

{
  byte cVar1;
  
  PTR_FUN_801dbb28[(byte)param_1[1]]();
  if ((*param_1 != '\0') && (param_1[7] == '\0')) {
    cVar1 = 0x1au;
    if (param_1[0x32] == '\0') {
      cVar1 = DAT_8015a005;
    }
    param_1[0x24] = cVar1;
    FUN_80104a68(param_1);
  }
  return;
}

