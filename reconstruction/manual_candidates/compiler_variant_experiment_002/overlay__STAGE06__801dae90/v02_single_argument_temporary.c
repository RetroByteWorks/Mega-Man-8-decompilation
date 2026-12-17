/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE06:0x801dae90.
 * Evidence: movement; resident target 80104ccc FUN_80104ccc | family member overlay:STAGE03:801dc404.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_80104ccc();
extern int FUN_801db0a8();

void FUN_801dae90(int param_1)

{
    int mm8_codegen_temp;
  u32 uVar1;
  
  if (0xa400 < *(int *)(param_1 + 0x18) + 0x5200U) {
    uVar1 = 0xffffae00;
    if (0 < *(int *)(param_1 + 0x18)) {
      uVar1 = 0x5200;
    }
    *(u32 *)(param_1 + 0x18) = uVar1;
    *(int *)(param_1 + 0x20) = -*(int *)(param_1 + 0x20);
  }
  mm8_codegen_temp = param_1;
  FUN_80104ccc(mm8_codegen_temp);
  FUN_801db0a8(param_1);
  return;
}

