/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801da0c0.
 * Evidence: animation; resident target 8010488c FUN_8010488c | family member overlay:STAGE01:801dff80.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_8010488c();

void FUN_801da0c0(int param_1)

{
  *(u8 *)(param_1 + 0x51) = 1;
  *(u8 *)(param_1 + 0x52) = 0x16;
  FUN_8010488c(param_1,10);
  *(u8 *)(param_1 + 0x50) = 0;
  *(u8 *)(param_1 + 0x5e) = 0;
  *(u32 *)(param_1 + 0x18) = 0;
  *(u8 *)(param_1 + 3) = 1;
  *(u8 *)(param_1 + 4) = 0;
  return;
}

