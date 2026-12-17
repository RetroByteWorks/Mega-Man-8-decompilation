/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE04:801d9fdc.
 * Evidence correction: table-index-scale; unattempted exact-shape single dispatch.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE04:0x801d9fdc.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_801049c0();

void FUN_801d9fdc(int param_1)

{
  PTR_FUN_801e6d6c[*(byte *)(param_1 + 2)]();
  FUN_801049c0(param_1);
  return;
}

