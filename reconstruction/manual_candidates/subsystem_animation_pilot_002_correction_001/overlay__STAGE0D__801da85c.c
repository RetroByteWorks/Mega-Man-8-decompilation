/* Assembly-guided manual reconstruction; animation pilot 002 contract correction.
 * Identity: overlay:STAGE0D:0x801da85c.
 * Evidence: animation; resident target 8010488c FUN_8010488c | resident target 801049c0 FUN_801049c0 | family member overlay:STAGE01:801e071c.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern void FUN_8010488c(int, int);
extern void FUN_801049c0(int);

void FUN_801da85c(int param_1)

{
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(u8 *)(param_1 + 0x51) = 1;
    *(u8 *)(param_1 + 0x52) = 0x14;
    FUN_8010488c(param_1,9);
    *(u8 *)(param_1 + 3) = 5;
  }
  FUN_801049c0(param_1);
  return;
}


