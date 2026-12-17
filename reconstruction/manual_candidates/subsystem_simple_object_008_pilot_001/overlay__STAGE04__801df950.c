/* Assembly-guided iterative C matching pilot 001.
 * Identity: overlay:STAGE04:801df950.
 * Evidence variant: table-index-scale; preferred GCC 2.7.2 raw distance 1 words.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE04:0x801df950.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_008/mm8_simple_object_008_types.h"

extern int FUN_801049c0();
extern int FUN_801e1020();

void FUN_801df950(int param_1)

{
  PTR_LAB_801e7154[*(byte *)(param_1 + 3)]();
  FUN_801049c0(param_1);
  FUN_801e1020(param_1);
  return;
}

