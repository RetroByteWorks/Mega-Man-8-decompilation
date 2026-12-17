/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801f5630.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801049c0();

void FUN_801f5630(int param_1)

{
  FUN_801049c0();
  *(char *)(param_1 + 0x54) = *(char *)(param_1 + 0x54) + -1;
  if (*(char *)(param_1 + 0x54) == '\0') {
    *(u8 *)(param_1 + 2) = 3;
    *(u32 *)(param_1 + 0x14) = 0;
    *(u32 *)(param_1 + 0x18) = 0;
    *(u32 *)(param_1 + 0x1c) = 0xffffc000;
  }
  return;
}

