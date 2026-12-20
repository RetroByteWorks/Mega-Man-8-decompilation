/* Assembly-guided manual reconstruction; animation pilot 002 contract correction.
 * Identity: overlay:STAGE0D:0x801d8dc4.
 * Evidence: animation; resident target 8010488c FUN_8010488c | family member overlay:STAGE01:801dec84.
 * The target assembly and structure offsets were independently reviewed. */
#include "mm8_simple_object_007_types.h"

extern int FUN_800fd100();
extern void FUN_8010488c(int, int);

void FUN_801d8dc4(int param_1)

{
  if (*(short *)(param_1 + 0x2e) < 0) {
    *(u8 *)(param_1 + 0x51) = 1;
    *(u8 *)(param_1 + 0x52) = 0x2d;
    FUN_8010488c(param_1,0x16);
    FUN_800fd100(0x13e);
    *(u8 *)(param_1 + 3) = 3;
  }
  return;
}


