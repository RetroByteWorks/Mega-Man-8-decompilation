/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE03:0x801e7ae4.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68 | resident target 801058bc FUN_801058bc.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern int FUN_801058bc();
extern u32 DAT_801d291a;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e7ae4(int param_1)

{
  (*(code *)(&PTR_FUN_801e9f88)[*(byte *)(param_1 + 1)])();
  FUN_80104a68(param_1);
  if (0x1ae < ((int)*(short *)(param_1 + 0xe) - (int)DAT_801d291a) + 0x37U) {
    FUN_801058bc(param_1);
  }
  return;
}

