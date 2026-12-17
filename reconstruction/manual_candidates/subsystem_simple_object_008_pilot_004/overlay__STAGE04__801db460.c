/* Assembly-guided iterative C matching pilot 004.
 * Identity: overlay:STAGE04:801db460.
 * Evidence correction: verified-global-address-and-unsigned-constant; derived from pilot-003 raw words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE04:801db460.
 * Evidence correction: table-index-scale; previously attempted GCC 2.7.2 near match.
 * GCC 2.7.2 prior raw distance: 4 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE04:0x801db460.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern int FUN_80106214();
extern int FUN_80107bf4();

void FUN_801db460(int param_1)

{
  PTR_FUN_801e6dd0[*(byte *)(param_1 + 1)]();
  FUN_80107bf4(param_1,0x8016e23cu,5u);
  FUN_80106214(param_1);
  FUN_80104a68(param_1);
  return;
}

