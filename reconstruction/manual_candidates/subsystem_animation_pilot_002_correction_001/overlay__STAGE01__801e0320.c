/* Assembly-guided manual reconstruction; animation pilot 002 contract correction.
 * Identity: overlay:STAGE01:0x801e0320.
 * Evidence: animation; resident target 8010488c FUN_8010488c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern void FUN_8010488c(int, int);

void FUN_801e0320(int param_1)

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


