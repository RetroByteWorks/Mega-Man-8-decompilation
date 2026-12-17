/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801f76ac.
 * Evidence: movement; resident target 801050e4 FUN_801050e4 | resident target 80105120 FUN_80105120 | resident target 80104c34 FUN_80104c34 | family member overlay:STAGE02:801e4764.
 * The target assembly and structure offsets were independently reviewed. */
#include "subsystem_simple_object_007__mm8_simple_object_007_types.h"

extern int FUN_80104a68();
extern int FUN_80104c34();
extern int FUN_801050e4();
extern int FUN_80105120();

void FUN_801f76ac(int param_1)

{
    int mm8_codegen_temp;
  u8 uVar1;
  
  uVar1 = FUN_801050e4(param_1,*(u32 *)(param_1 + 0x44));
  FUN_80105120(param_1,0x600,uVar1);
  mm8_codegen_temp = param_1;
  FUN_80104c34(mm8_codegen_temp);
  FUN_80104a68(param_1);
  return;
}

