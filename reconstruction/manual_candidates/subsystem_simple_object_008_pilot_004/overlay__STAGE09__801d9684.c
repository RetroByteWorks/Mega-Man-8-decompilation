/* Assembly-guided iterative C matching pilot 004.
 * Identity: overlay:STAGE09:801d9684.
 * Evidence correction: byte-global-width-and-unsigned-constant; derived from pilot-003 raw words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE09:801d9684.
 * Evidence correction: table-index-scale; previously attempted GCC 2.7.2 near match.
 * GCC 2.7.2 prior raw distance: 3 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE09:0x801d9684.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80103184();
extern int FUN_80104a68();
extern byte DAT_801c336c;

void FUN_801d9684(char *param_1)

{
  PTR_FUN_801dba60[(byte)param_1[1]]();
  if ((*param_1 != '\0') && (DAT_801c336c == 3u)) {
    FUN_80103184(param_1);
    FUN_80104a68(param_1);
  }
  return;
}

