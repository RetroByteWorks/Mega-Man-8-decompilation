/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE04:0x801e214c.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801049c0();
extern u32 DAT_801e71a8;

void FUN_801e214c(int param_1)

{
  FUN_801049c0();
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(undefined **)(param_1 + 0x3c) = &DAT_801e71a8;
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  return;
}

