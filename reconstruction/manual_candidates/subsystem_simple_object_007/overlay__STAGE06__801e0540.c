/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE06:0x801e0540.
 * Evidence: movement; resident target 80104d18 FUN_80104d18.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104d18();
extern u32 DAT_801d291c;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e0540(int param_1)

{
  u32 uVar1;
  
  *(char *)(param_1 + 3) = *(char *)(param_1 + 3) + '\x01';
  uVar1 = 0xfffc0000;
  if (DAT_801d291c + 0x30 <= (int)*(short *)(param_1 + 0x12)) {
    uVar1 = 0x40000;
  }
  *(u32 *)(param_1 + 0x18) = uVar1;
  FUN_80104d18();
  return;
}

