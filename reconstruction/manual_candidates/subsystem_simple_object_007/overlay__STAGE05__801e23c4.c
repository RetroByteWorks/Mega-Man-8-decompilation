/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE05:0x801e23c4.
 * Evidence: animation; resident target 801049c0 FUN_801049c0.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801049c0();

void FUN_801e23c4(int param_1)

{
  char cVar1;
  
  FUN_801049c0();
  cVar1 = *(char *)(param_1 + 0x50) + -1;
  *(char *)(param_1 + 0x50) = cVar1;
  if (cVar1 == '\0') {
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  return;
}

