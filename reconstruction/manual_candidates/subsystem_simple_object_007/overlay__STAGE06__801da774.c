/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE06:0x801da774.
 * Evidence: object_management; resident target 80105864 FUN_80105864.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801047c8();
extern int FUN_80105864();
extern u32 DAT_8015e24a;
extern u32 DAT_801d2979;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801da774(int param_1)

{
  char cVar1;
  
  (*(code *)(&PTR_FUN_801e5768)[*(byte *)(param_1 + 1)])();
  if (0x46e < DAT_8015e24a) {
    DAT_801d2979 = 2;
  }
  cVar1 = FUN_801047c8(param_1);
  if (cVar1 == '\0') {
    FUN_80105864(param_1);
  }
  return;
}

