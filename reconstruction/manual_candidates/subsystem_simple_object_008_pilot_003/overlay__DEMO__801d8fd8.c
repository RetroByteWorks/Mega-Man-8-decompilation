/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:DEMO:801d8fd8.
 * Evidence correction: table-index-scale; unattempted exact-shape single dispatch.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:DEMO:0x801d8fd8.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80104a68();

void FUN_801d8fd8(int param_1)

{
  *(u8 *)(param_1 + 0x3a) = **(u8 **)(param_1 + 0x1c);
  PTR_FUN_801dbd68[*(byte *)(param_1 + 1)]();
  FUN_80104a68(param_1);
  return;
}

