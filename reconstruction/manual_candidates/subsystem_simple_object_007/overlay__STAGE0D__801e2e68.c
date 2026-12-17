/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801e2e68.
 * Evidence: object_management; resident target 80104a68 FUN_80104a68 | resident target 80105864 FUN_80105864 | family member overlay:STAGE04:801e420c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801047c8();
extern int FUN_80104a68();
extern int FUN_80104ccc();
extern int FUN_80105864();
extern u32 DAT_80170574;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e2e68(u32 param_1)

{
  int iVar1;
  
  FUN_80104ccc();
  if ((DAT_80170574 & 1) != 0) {
    FUN_80104a68(param_1);
    iVar1 = FUN_801047c8(param_1);
    if (iVar1 == 0) {
      FUN_80105864(param_1);
    }
  }
  return;
}

