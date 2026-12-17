/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0B:0x801dd8bc.
 * Evidence: movement; resident target 80104c34 FUN_80104c34 | family member overlay:STAGE03:801de274.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104c34();
extern u32 DAT_801d291a;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801dd8bc(int param_1)

{
  FUN_80104c34();
  if ((int)*(short *)(param_1 + 0xe) - (int)DAT_801d291a <=
      (int)((uint)*(byte *)(param_1 + 7) * 0x28 + 0x58)) {
    *(u8 *)(param_1 + 2) = 1;
    *(u8 *)(param_1 + 3) = 0;
  }
  return;
}

