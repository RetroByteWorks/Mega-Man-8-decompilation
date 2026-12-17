/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE06:0x801e0c88.
 * Evidence: movement; resident target 80104d18 FUN_80104d18.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104d18();
extern u32 DAT_801d291c;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e0c88(int param_1)

{
  if (*(int *)(param_1 + 0x18) < -0x80000) {
    *(int *)(param_1 + 0x18) = *(int *)(param_1 + 0x18) + 0x8000;
  }
  FUN_80104d18(param_1);
  if (DAT_801d291c + 0x140 <= (int)*(short *)(param_1 + 0x12)) {
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 0x5a) = 0;
    *(u8 *)(param_1 + 0x57) = 8;
    *(u8 *)(param_1 + 0x56) = 8;
  }
  return;
}

