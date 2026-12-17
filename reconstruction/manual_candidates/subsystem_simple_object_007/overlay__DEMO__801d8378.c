/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:DEMO:0x801d8378.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105864();
extern u32 DAT_8017054c;
extern u32 DAT_801cf840;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801d8378(int param_1)

{
  (*(code *)(&PTR_FUN_801dbc90)[*(byte *)(param_1 + 1)])(param_1,&DAT_8017054c);
  if ((DAT_801cf840 == '\x03') || (DAT_8017054c == 0x204)) {
    FUN_80105864(param_1);
  }
  return;
}

