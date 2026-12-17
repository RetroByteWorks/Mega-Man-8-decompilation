/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE03:0x801e584c.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_801049c0();
extern int FUN_801119e0();
extern int FUN_801e6634();

void FUN_801e584c(int param_1)

{
  FUN_801049c0();
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(u8 *)(param_1 + 1) = 3;
    *(u8 *)(param_1 + 2) = 0;
    FUN_801119e0(*(short *)(param_1 + 0xe) + -8,0x40);
    FUN_801e6634(param_1);
  }
  return;
}

