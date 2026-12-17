/* Assembly-guided manual reconstruction; subsystem-simple-object-008.
 * Identity: overlay:STAGE01:0x801e0774.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * Target assembly, boundaries, and structure offsets were independently reviewed. */
#include "mm8_simple_object_008_types.h"

extern int FUN_801049c0();

void FUN_801e0774(int param_1)

{
  char cVar1;
  
  if (*(short *)(param_1 + 0x2e) < 0) {
    cVar1 = *(char *)(param_1 + 0x50) + -1;
    *(char *)(param_1 + 0x50) = cVar1;
    if (cVar1 == '\0') {
      *(u8 *)(param_1 + 2) = 0;
      *(u8 *)(param_1 + 3) = 0;
      *(u8 *)(param_1 + 4) = 0;
    }
    else {
      *(u8 *)(param_1 + 3) = 1;
    }
  }
  FUN_801049c0();
  return;
}

