/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801e5288.
 * Evidence: animation; resident target 801049c0 FUN_801049c0 | family member overlay:STAGE06:801dd5e0.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801049c0();

void FUN_801e5288(int param_1)

{
  char cVar1;
  
  FUN_801049c0();
  if ((*(short *)(param_1 + 0x2e) < 0) &&
     (cVar1 = *(char *)(param_1 + 0x50) + -1, *(char *)(param_1 + 0x50) = cVar1, cVar1 == '\0')) {
    *(u8 *)(param_1 + 2) = 0;
    *(u8 *)(param_1 + 3) = 0;
    *(u8 *)(param_1 + 4) = 0;
  }
  return;
}

