/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE08:0x801de8c4.
 * Evidence: movement; resident target 80105120 FUN_80105120.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_80105120();
extern int FUN_8010544c();
extern u32 DAT_8017035a;

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_801de8c4(int param_1,u16 param_2)

{
  *(u8 *)(param_1 + 0x27) = 9;
  *(u16 *)(param_1 + 0x2c) = DAT_8017035a;
  FUN_80105120(param_1,param_2,*(u8 *)(param_1 + 0x52));
  FUN_8010544c(param_1,0xc);
  return;
}

