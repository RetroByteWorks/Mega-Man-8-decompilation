/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801e10d8.
 * Evidence: animation; resident target 801049c0 FUN_801049c0 | family member overlay:STAGE04:801e247c.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_801049c0();

void FUN_801e10d8(int param_1)

{
  FUN_801049c0();
  if ((*(char *)(param_1 + 0x5e) == '\x01') && (*(short *)(param_1 + 0x2e) < 0)) {
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  return;
}

