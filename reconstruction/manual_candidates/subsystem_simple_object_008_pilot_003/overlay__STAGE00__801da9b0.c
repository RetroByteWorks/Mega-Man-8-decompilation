/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE00:801da9b0.
 * Evidence correction: unsigned-byte-wrap-constant; pilot-002 residual with exact raw-word evidence.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided iterative C matching pilot 002.
 * Identity: overlay:STAGE00:801da9b0.
 * Evidence variant: proven table-index scale correction; GCC 2.7.2 raw distance 2 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE00:0x801da9b0.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_801049c0();

void FUN_801da9b0(int param_1)

{
  PTR_FUN_801e271c[*(byte *)(param_1 + 4)]();
  FUN_801049c0(param_1);
  *(byte *)(param_1 + 0x5d) = (*(byte *)(param_1 + 0x32) & 0xf) + 0xf8u;
  return;
}

