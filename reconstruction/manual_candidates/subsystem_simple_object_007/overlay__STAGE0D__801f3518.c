/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801f3518.
 * Evidence: animation; resident target 801049c0 FUN_801049c0 | family member overlay:STAGE07:801dd560.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_801049c0();

void FUN_801f3518(int param_1)

{
  int iVar1;
  
  iVar1 = *(int *)(param_1 + 0x4c);
  FUN_801049c0();
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(u8 *)(iVar1 + 0x51) = 0xff;
    *(u8 *)(param_1 + 2) = 1;
  }
  return;
}

