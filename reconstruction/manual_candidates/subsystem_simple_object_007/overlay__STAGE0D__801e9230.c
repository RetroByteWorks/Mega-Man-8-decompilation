/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801e9230.
 * Evidence: movement; resident target 80104db0 FUN_80104db0.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80104db0();
extern int FUN_801ea58c();

void FUN_801e9230(int param_1)

{
  u8 uVar1;
  
  (*(code *)(&PTR_FUN_801f8a5c)[*(byte *)(param_1 + 3)])();
  uVar1 = FUN_80104db0((int)*(short *)(param_1 + 0xe),(int)*(short *)(param_1 + 0x12),
                          (int)*(short *)(param_1 + 0x5a),(int)*(short *)(param_1 + 0x58));
  *(u8 *)(param_1 + 0x5c) = uVar1;
  FUN_801ea58c();
  return;
}

