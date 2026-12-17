/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801e0da8.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801049c0();
extern u32 DAT_801f8420;

void FUN_801e0da8(int param_1)

{
  FUN_801049c0();
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(undefined **)(param_1 + 0x3c) = &DAT_801f8420;
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  return;
}

