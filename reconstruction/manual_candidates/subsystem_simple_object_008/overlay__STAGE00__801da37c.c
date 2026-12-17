/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE00:0x801da37c.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_801049c0();
extern int FUN_801daad8();

void FUN_801da37c(int param_1)

{
  *(u8 *)(param_1 + 0x5d) = 0;
  FUN_801049c0();
  if (1 < *(byte *)(param_1 + 0x5f)) {
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
    *(u8 *)(param_1 + 0x5e) = 0;
    *(u8 *)(param_1 + 0x50) = 0x1e;
    FUN_801daad8();
  }
  return;
}

