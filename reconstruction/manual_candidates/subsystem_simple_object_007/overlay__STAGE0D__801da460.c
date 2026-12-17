/* Assembly-guided manual reconstruction; subsystem-simple-object-007.
 * Identity: overlay:STAGE0D:0x801da460.
 * Evidence: animation; resident target 8010488c FUN_8010488c | family member overlay:STAGE01:801e0320.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_8010488c();

void FUN_801da460(int param_1)

{
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(u8 *)(param_1 + 0x51) = 4;
    *(u8 *)(param_1 + 0x52) = 8;
    FUN_8010488c(param_1,4);
    *(u8 *)(param_1 + 0x43) = 1;
    *(u8 *)(param_1 + 3) = 2;
  }
  return;
}

