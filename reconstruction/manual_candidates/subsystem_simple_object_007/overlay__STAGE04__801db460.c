/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE04:0x801db460.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern int FUN_80106214();
extern int FUN_80107bf4();

void FUN_801db460(int param_1)

{
  (*(code *)(&PTR_FUN_801e6dd0)[*(byte *)(param_1 + 1)])();
  FUN_80107bf4(param_1,0x8015e23c,5);
  FUN_80106214(param_1);
  FUN_80104a68(param_1);
  return;
}

