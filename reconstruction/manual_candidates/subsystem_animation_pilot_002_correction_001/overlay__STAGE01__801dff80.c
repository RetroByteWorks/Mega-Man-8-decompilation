/* Assembly-guided manual reconstruction; animation pilot 002 contract correction.
 * Identity: overlay:STAGE01:0x801dff80.
 * Evidence: animation; resident target 8010488c FUN_8010488c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern void FUN_8010488c(int, int);

void FUN_801dff80(int param_1)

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


