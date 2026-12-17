/* Assembly-guided iterative C matching pilot 003.
 * Identity: overlay:STAGE02:801e3394.
 * Evidence correction: table-index-scale; unattempted exact-shape single dispatch.
 * No assembly instructions; strict raw verification remains required. */
/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE02:0x801e3394.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "../subsystem_simple_object_007/mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern u32 DAT_8015e23c;

void FUN_801e3394(int param_1)

{
  PTR_FUN_801e89f0[*(byte *)(param_1 + 1)](param_1,&DAT_8015e23c);
  FUN_80104a68(param_1);
  return;
}

