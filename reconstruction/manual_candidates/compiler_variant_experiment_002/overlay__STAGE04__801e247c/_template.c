/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE04:0x801e247c.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_801049c0();

void FUN_801e247c(int param_1)

{
  FUN_801049c0();
  if ((*(char *)(param_1 + 0x5e) == '\x01') && (*(short *)(param_1 + 0x2e) < 0)) {
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  return;
}

