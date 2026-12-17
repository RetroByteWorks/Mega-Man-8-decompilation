/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0B:0x801e17f0.
 * Evidence: movement; resident target 80104c9c FUN_80104c9c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104c9c();
extern u32 DAT_801d291a;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e17f0(int param_1)

{
  FUN_80104c9c();
  if ((int)*(short *)(param_1 + 0xe) < DAT_801d291a + 0x38) {
    *(short *)(param_1 + 0xe) = DAT_801d291a + 0x38;
    *(u8 *)(param_1 + 0x50) = 0x40;
    *(u32 *)(param_1 + 0x14) = 0;
    *(u32 *)(param_1 + 0x1c) = 0;
    *(u8 *)(param_1 + 4) = 7;
  }
  return;
}

