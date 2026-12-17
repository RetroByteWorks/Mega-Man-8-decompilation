/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE06:0x801e0a08.
 * Evidence: movement; resident target 80104d18 FUN_80104d18.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104d18();
extern u32 DAT_8015e24e;
extern u32 DAT_801d291c;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801e0a08(int param_1)

{
  FUN_80104d18();
  if (DAT_8015e24e + 0x28 < (int)*(short *)(param_1 + 0x12)) {
    *(char *)(param_1 + 3) = *(char *)(param_1 + 3) + '\x01';
    *(short *)(param_1 + 0x58) = *(short *)(param_1 + 0x12) - DAT_801d291c;
  }
  return;
}

